import * as exposes from 'zigbee-herdsman-converters/lib/exposes';
import { binary, deviceEndpoints, enumLookup, identify, numeric, setupConfigureForBinding } from 'zigbee-herdsman-converters/lib/modernExtend';

// Constants
const NUMBER_OF_SENSORS = 4;
const SENSOR_ENDPOINT_BASE = 1;
const SENSOR_REPORTING_INTERVAL_MINIMUM_SEC = 0; // No minimum: a changed value is reported at once.
const SENSOR_REPORTING_INTERVAL_MAXIMUM_SEC = 30;
const SENSOR_REPORTING_THRESHOLD = 1.0;
const SENSOR_VALUE_PRECISION = 0;
const SENSOR_RAW_VALUE_ATTRIBUTE_ID = 0xf000; // Analog Input cluster attribute (uint32): encoded sensor raw value.
const SENSOR_RAW_VALUE_MODULO = 100000; // Sensor raw value (Ω) = attribute value % SENSOR_RAW_VALUE_MODULO.
const LEVEL_ENDPOINT_BASE = SENSOR_ENDPOINT_BASE + NUMBER_OF_SENSORS;
const LEVEL_NAMES = ['empty', 'full'];
const LEVEL_MINIMUM_OHM = 0;
const LEVEL_MAXIMUM_OHM = 300;
const STEM_TYPE_ENDPOINT = LEVEL_ENDPOINT_BASE + LEVEL_NAMES.length;
const STEM_TYPE_NAME = 'type';
const STEM_TYPES = { American: 1, European: 2 };
const LIQUID_LEVEL_ICON = 'mdi:waves';

// Generate endpoints dictionary
const endpointMapping = {};
for (let i = 0; i < NUMBER_OF_SENSORS; i++) {
  const endpointId = SENSOR_ENDPOINT_BASE + i;
  endpointMapping[`sensor_${endpointId}`] = endpointId;
}

// Generate level endpoints dictionary (level calibration) and the stem type endpoint
const levelEndpointMapping = {};
for (let i = 0; i < LEVEL_NAMES.length; i++) {
  levelEndpointMapping[LEVEL_NAMES[i]] = LEVEL_ENDPOINT_BASE + i;
}
const stemTypeEndpointMapping = { [STEM_TYPE_NAME]: STEM_TYPE_ENDPOINT };

// Liquid level percentage of each sensor (stem).
// The device sends a changed value within a second of the float reaching another step of the stem.
const liquidLevel = numeric({
  name: 'liquid_level',
  cluster: 'genAnalogInput',
  attribute: 'presentValue',
  label: 'Liquid level',
  description: 'Liquid level percentage between the empty (0%) and the full (100%) line',
  endpointNames: Object.keys(endpointMapping),
  valueMin: 0.0,
  valueMax: 100.0,
  unit: '%',
  precision: SENSOR_VALUE_PRECISION,
  access: 'STATE_GET',
  reporting: {
    min: SENSOR_REPORTING_INTERVAL_MINIMUM_SEC,
    max: SENSOR_REPORTING_INTERVAL_MAXIMUM_SEC,
    change: SENSOR_REPORTING_THRESHOLD,
  },
});
// Set the Home Assistant icon on the exposes themselves (numeric() only takes a 'homeassistant' argument in recent versions)
for (const expose of liquidLevel.exposes) {
  expose.withHomeAssistant({ icon: LIQUID_LEVEL_ICON });
}

// Sensor raw value (stem resistance in Ω, read-only) of each sensor.
// The device sends it in the same report as the liquid level value. It is published together with the liquid level value only,
// so it never triggers an update on its own (a raw value received alone is kept until the next liquid level value arrives).
const sensorRawValues = new Map();
const sensorRawValue = {
  exposes: Object.keys(endpointMapping).map((endpointName) =>
    exposes.presets
      .numeric('raw_value', exposes.access.STATE)
      .withUnit('Ω')
      .withDescription('Sensor raw value (stem resistance, 9999 without a stem)')
      .withEndpoint(endpointName)
      .withCategory('diagnostic'),
  ),
  fromZigbee: [
    {
      cluster: 'genAnalogInput',
      type: ['attributeReport', 'readResponse'],
      convert: (model, msg, publish, options, meta) => {
        const endpointName = Object.keys(endpointMapping).find((name) => endpointMapping[name] === msg.endpoint.ID);
        if (endpointName === undefined) return;
        const key = `${msg.device.ieeeAddr}/${msg.endpoint.ID}`;
        if (SENSOR_RAW_VALUE_ATTRIBUTE_ID in msg.data) {
          sensorRawValues.set(key, msg.data[SENSOR_RAW_VALUE_ATTRIBUTE_ID] % SENSOR_RAW_VALUE_MODULO);
        }
        if (!('presentValue' in msg.data) || !sensorRawValues.has(key)) return;
        return { [`raw_value_${endpointName}`]: sensorRawValues.get(key) };
      },
    },
  ],
  isModernExtend: true,
};

// Stem fault of each sensor (one Binary Input endpoint per stem): on while no stem answers or its resistance is outside the
// range of the stem type. The device reports it on change, after a join and once a minute, which only needs the binding below.
const stemFault = (endpointName) =>
  binary({
    name: 'stem_fault',
    cluster: 'genBinaryInput',
    attribute: 'presentValue',
    valueOn: [true, 1],
    valueOff: [false, 0],
    label: 'Stem fault',
    description: 'On while no stem answers or its resistance is outside the range of the stem type (the liquid level keeps its last value)',
    endpointName: endpointName,
    access: 'STATE_GET',
    entityCategory: 'diagnostic',
    reporting: false,
  });

// Level calibration: the stem resistance at the empty (0%) and at the full (100%) line, kept by the device.
// The device reports a value itself when it corrects a rejected one, after a stem type change and after a join, which only
// needs the binding below.
const levelCalibration = numeric({
  name: 'level',
  cluster: 'genAnalogOutput',
  attribute: 'presentValue',
  label: 'Level',
  description: 'Stem resistance used for calibration (empty = 0%, full = 100%)',
  endpointNames: Object.keys(levelEndpointMapping),
  valueMin: LEVEL_MINIMUM_OHM,
  valueMax: LEVEL_MAXIMUM_OHM,
  valueStep: 1,
  unit: 'Ω',
  precision: 0,
  access: 'ALL',
  entityCategory: 'config',
  reporting: false,
});

// Stem type: the resistance curve of the stems (Analog Output, written as 1 or 2). A new stem type puts the level calibration
// back to the ends of that type's own curve.
const stemType = enumLookup({
  name: 'stem',
  lookup: STEM_TYPES,
  cluster: 'genAnalogOutput',
  attribute: 'presentValue',
  label: 'Stem',
  description: 'Stem resistance curve: American (240 Ω empty to 33 Ω full) or European (0 Ω empty to 180 or 190 Ω full). Changing it resets the level calibration',
  endpointName: STEM_TYPE_NAME,
  access: 'ALL',
  entityCategory: 'config',
  reporting: false,
});

// Bind the stem fault, level calibration and stem type endpoints, so that the reports the device sends on its own reach
// Zigbee2MQTT (the liquid level extend binds its own cluster).
const bindings = {
  configure: [
    setupConfigureForBinding('genBinaryInput', 'input', Object.keys(endpointMapping)),
    setupConfigureForBinding('genAnalogOutput', 'input', [...Object.keys(levelEndpointMapping), STEM_TYPE_NAME]),
  ],
  isModernExtend: true,
};

// Zigbee2MQTT names a Home Assistant entity "<label> <endpoint name>" ("Liquid level sensor_1"); shorten it to "Liquid level 1",
// and give the liquid level its state class (long-term statistics) and the stem fault its device class (Problem / OK).
const overrideHaDiscoveryPayload = (payload) => {
  if (typeof payload.name !== 'string') return;
  payload.name = payload.name.replace(/ sensor_(\d+)$/, ' $1');
  if (payload.name.startsWith('Liquid level ')) {
    payload.state_class = 'measurement';
  } else if (payload.name.startsWith('Stem fault ')) {
    payload.device_class = 'problem';
  }
};

// Default Export
export default {
  zigbeeModel: ['LiquidLevelSensor'],
  model: 'LiquidLevelSensor',
  vendor: 'ByteZoo.com',
  description: 'Liquid Level Sensor Zigbee Device',
  meta: {
    overrideHaDiscoveryPayload: overrideHaDiscoveryPayload,
  },
  extend: [
    deviceEndpoints({ endpoints: { ...endpointMapping, ...levelEndpointMapping, ...stemTypeEndpointMapping } }),
    liquidLevel,
    sensorRawValue,
    ...Object.keys(endpointMapping).map(stemFault),
    levelCalibration,
    stemType,
    identify(), // Identify button with the option identify_timeout: the built-in LED blinks
    bindings,
  ],
};
