import asyncio

import aioesphomeapi

sensors = {}


def listener(state):
    global sensors
    print(sensors[state.key] + "=  " + str(state.state))


async def main():
    global sensors
    sensors = {}
    """Connect to an ESPHome device and wait for state changes."""
    cli = aioesphomeapi.APIClient(
        address="192.168.3.93",
        port=6053,
        password=None,
        noise_psk="mY2PuxeI7kVcAZIITrg+sOE6UOCP1TYNmWBdlmjxP94=",
    )
    await cli.connect(login=True)

    # List all entities of the device
    entities = await cli.list_entities_services()
    for val in entities[0]:
        print(val)
        sensors[val.key] = val.object_id
    cli.subscribe_states(listener)


if __name__ == '__main__':
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        asyncio.run(main())
        loop.run_until_complete(main())
        loop.run_forever()
    except KeyboardInterrupt:
        pass
