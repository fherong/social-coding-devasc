import os
import sys
from ncclient import manager

HOST = os.getenv("NETCONF_HOST", "sandbox-iosxe-latest-1.cisco.com")
PORT = int(os.getenv("NETCONF_PORT", "830"))
USER = os.getenv("NETCONF_USER", "developer")
PASSWORD = os.getenv("NETCONF_PASS", "")
MOCK_MODE = os.getenv("NETCONF_MOCK", "false").lower() == "true"

INTERFACE_FILTER = """
<filter>
  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    <interface>
      <name/>
      <enabled/>
    </interface>
  </interfaces>
</filter>
"""


def main():
    if MOCK_MODE:
        print("[MOCK] NETCONF check skipped — simulated device state: OK")
        sys.exit(0)

    if not PASSWORD:
        print("Error: NETCONF_PASS is not set.")
        sys.exit(1)

    with manager.connect(
        host=HOST,
        port=PORT,
        username=USER,
        password=PASSWORD,
        hostkey_verify=False,
        timeout=20,
    ) as m:
        reply = m.get_config(source="running", filter=INTERFACE_FILTER)
        print("NETCONF get-config succeeded.")
        print(reply.xml[:300])


if __name__ == "__main__":
    main()