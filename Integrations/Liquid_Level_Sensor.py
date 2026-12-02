"""Liquid Level Sensor Zigbee Device (ByteZoo.com) - Home Assistant ZHA quirk (quirks v2)."""

from enum import IntEnum
from typing import Final

from zhaquirks.builder import (
    PERCENTAGE,
    BinarySensorDeviceClass,
    EntityPlatform,
    EntityType,
    QuirkBuilder,
    ReportingConfig,
    SensorStateClass,
)
from zhaquirks.clusters import CustomCluster
import zigpy.types as t
from zigpy.zcl.clusters.general import AnalogInput, AnalogOutput, BinaryInput
from zigpy.zcl.foundation import ZCLAttributeAccess, ZCLAttributeDef

# Constants (keep in sync with Liquid_Level_Sensor/main/liquid_level_sensor.c)
NUMBER_OF_SENSORS: Final = 4
SENSOR_ENDPOINT_BASE: Final = 1
SENSOR_REPORTING_INTERVAL_MINIMUM_SEC: Final = 0  # No minimum: a changed value is reported at once.
SENSOR_REPORTING_INTERVAL_MAXIMUM_SEC: Final = 30
SENSOR_REPORTING_THRESHOLD: Final = 1
SENSOR_RAW_VALUE_ATTRIBUTE_ID: Final = 0xF000  # Analog Input cluster attribute (uint32): encoded sensor raw value.
SENSOR_RAW_VALUE_MODULO: Final = 100000  # Sensor raw value (Ω) = attribute value % SENSOR_RAW_VALUE_MODULO.
SENSOR_RAW_VALUE_REPORTING_THRESHOLD: Final = SENSOR_RAW_VALUE_MODULO // 2
STEM_FAULT_REPORTING_INTERVAL_MAXIMUM_SEC: Final = 60
LEVEL_ENDPOINT_BASE: Final = SENSOR_ENDPOINT_BASE + NUMBER_OF_SENSORS
LEVEL_NAMES: Final = ("empty", "full")
LEVEL_MINIMUM_OHM: Final = 0
LEVEL_MAXIMUM_OHM: Final = 300
STEM_TYPE_ENDPOINT: Final = LEVEL_ENDPOINT_BASE + len(LEVEL_NAMES)
SETTING_REPORTING_INTERVAL_MAXIMUM_SEC: Final = 900
UNIT_OHM: Final = "Ω"


class StemType(IntEnum):
    """Resistance curve of the stems (Analog Output present value, 1 or 2)."""

    American = 1  # 240 Ω empty to 33 Ω full, non-linear
    European = 2  # 0 Ω empty to 180 or 190 Ω full, linear


class LiquidLevelAnalogInput(CustomCluster, AnalogInput):
    """Analog Input cluster (liquid level percentage) with the additional sensor raw value attribute."""

    class AttributeDefs(AnalogInput.AttributeDefs):
        """Attribute definitions."""

        # Encoded as liquid level step * SENSOR_RAW_VALUE_MODULO + sensor raw value (Ω). The device reports it in the
        # same message as the liquid level value: a change of the liquid level value exceeds the reporting threshold
        # of both attributes, a change of the sensor raw value alone never does.
        raw_value: Final = ZCLAttributeDef(
            id=SENSOR_RAW_VALUE_ATTRIBUTE_ID,
            type=t.uint32_t,
            access=ZCLAttributeAccess.Read | ZCLAttributeAccess.Report,
        )


def decode_liquid_level(value: float) -> int:
    """Return the liquid level (%) as a whole number (the device reports whole percents)."""
    return round(value)


def decode_sensor_raw_value(value: int) -> int:
    """Return the sensor raw value (Ω) from the encoded attribute value."""
    return value % SENSOR_RAW_VALUE_MODULO


# Translation keys of the entities defined by this quirk
ENTITY_TRANSLATION_KEYS: Final[set[str]] = set()


def is_default_entity(entity) -> bool:
    """Return whether the entity is one of the generic ZHA entities (not defined by this quirk)."""
    return getattr(entity, "translation_key", None) not in ENTITY_TRANSLATION_KEYS


def entity_key(translation_key: str) -> str:
    """Register and return the translation key of an entity defined by this quirk."""
    ENTITY_TRANSLATION_KEYS.add(translation_key)
    return translation_key


builder = QuirkBuilder("ByteZoo.com", "LiquidLevelSensor")

# Liquid level sensors (stems): liquid level percentage, sensor raw value (read-only) and stem fault
for sensor in range(1, NUMBER_OF_SENSORS + 1):
    endpoint_id = SENSOR_ENDPOINT_BASE + sensor - 1
    builder = (
        builder.replaces(LiquidLevelAnalogInput, endpoint_id=endpoint_id)
        # Replace the generic ZHA Analog Input sensor (the filter also applies to the entities defined below)
        .prevent_default_entity_creation(
            endpoint_id=endpoint_id, cluster_id=AnalogInput.cluster_id, function=is_default_entity
        )
        # The device sends a changed value within a second of the float reaching another step of the stem
        .sensor(
            LiquidLevelAnalogInput.AttributeDefs.present_value.name,
            AnalogInput.cluster_id,
            endpoint_id=endpoint_id,
            suggested_display_precision=0,
            state_class=SensorStateClass.MEASUREMENT,
            unit=PERCENTAGE,
            attribute_converter=decode_liquid_level,
            reporting_config=ReportingConfig(
                min_interval=SENSOR_REPORTING_INTERVAL_MINIMUM_SEC,
                max_interval=SENSOR_REPORTING_INTERVAL_MAXIMUM_SEC,
                reportable_change=SENSOR_REPORTING_THRESHOLD,
            ),
            translation_key=entity_key(f"liquid_level_{sensor}"),
            fallback_name=f"Liquid level {sensor}",
        )
        # Stem resistance (9999 without a stem)
        .sensor(
            LiquidLevelAnalogInput.AttributeDefs.raw_value.name,
            AnalogInput.cluster_id,
            endpoint_id=endpoint_id,
            suggested_display_precision=0,
            entity_type=EntityType.DIAGNOSTIC,
            state_class=SensorStateClass.MEASUREMENT,
            unit=UNIT_OHM,
            attribute_converter=decode_sensor_raw_value,
            reporting_config=ReportingConfig(
                min_interval=SENSOR_REPORTING_INTERVAL_MINIMUM_SEC,
                max_interval=SENSOR_REPORTING_INTERVAL_MAXIMUM_SEC,
                reportable_change=SENSOR_RAW_VALUE_REPORTING_THRESHOLD,
            ),
            translation_key=entity_key(f"raw_value_{sensor}"),
            fallback_name=f"Raw value {sensor}",
        )
        # Replace the generic ZHA Binary Input sensor (the filter also applies to the entity defined below)
        .prevent_default_entity_creation(
            endpoint_id=endpoint_id, cluster_id=BinaryInput.cluster_id, function=is_default_entity
        )
        # On while no stem answers or its resistance is outside the range of the stem type (the liquid level keeps its
        # last value). The device reports it on change, after a join and once a minute. The unique ID suffix keeps the
        # entity apart from the liquid level, which reads the attribute of the same name on the Analog Input cluster.
        .binary_sensor(
            BinaryInput.AttributeDefs.present_value.name,
            BinaryInput.cluster_id,
            endpoint_id=endpoint_id,
            unique_id_suffix="stem_fault",
            entity_type=EntityType.DIAGNOSTIC,
            device_class=BinarySensorDeviceClass.PROBLEM,
            reporting_config=ReportingConfig(
                min_interval=0,
                max_interval=STEM_FAULT_REPORTING_INTERVAL_MAXIMUM_SEC,
                reportable_change=1,
            ),
            translation_key=entity_key(f"stem_fault_{sensor}"),
            fallback_name=f"Stem fault {sensor}",
        )
    )

# Level calibration: stem resistance (Ω) at the empty (0%) and at the full (100%) line, read / write
for index, name in enumerate(LEVEL_NAMES):
    endpoint_id = LEVEL_ENDPOINT_BASE + index
    # Replace the generic ZHA Analog Output number (the filter also applies to the entity defined below)
    builder = builder.prevent_default_entity_creation(
        endpoint_id=endpoint_id, cluster_id=AnalogOutput.cluster_id, function=is_default_entity
    ).number(
        AnalogOutput.AttributeDefs.present_value.name,
        AnalogOutput.cluster_id,
        endpoint_id=endpoint_id,
        min_value=LEVEL_MINIMUM_OHM,
        max_value=LEVEL_MAXIMUM_OHM,
        step=1,
        unit=UNIT_OHM,
        mode="box",
        # The reporting configuration also binds the cluster, so that the device can report a value it corrected.
        reporting_config=ReportingConfig(
            min_interval=SENSOR_REPORTING_INTERVAL_MINIMUM_SEC,
            max_interval=SETTING_REPORTING_INTERVAL_MAXIMUM_SEC,
            reportable_change=1,
        ),
        translation_key=entity_key(f"level_{name}"),
        fallback_name=f"Level {name}",
    )

# Stem type: the resistance curve of the stems, read / write (a new stem type puts the level calibration back to the
# ends of that type's own curve). A select on a float attribute needs an IntEnum.
builder = builder.prevent_default_entity_creation(
    endpoint_id=STEM_TYPE_ENDPOINT, cluster_id=AnalogOutput.cluster_id, function=is_default_entity
).enum(
    AnalogOutput.AttributeDefs.present_value.name,
    StemType,
    AnalogOutput.cluster_id,
    endpoint_id=STEM_TYPE_ENDPOINT,
    entity_platform=EntityPlatform.SELECT,
    entity_type=EntityType.CONFIG,
    reporting_config=ReportingConfig(
        min_interval=SENSOR_REPORTING_INTERVAL_MINIMUM_SEC,
        max_interval=SETTING_REPORTING_INTERVAL_MAXIMUM_SEC,
        reportable_change=1,
    ),
    translation_key=entity_key("stem_type"),
    fallback_name="Stem type",
)

builder.add_to_registry()
