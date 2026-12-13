# Network Fundamentals — Learning Notes

## Core concepts
- **IP address:** a logical address used to identify an interface on an IP network.
- **DNS:** translates domain names into records such as IP addresses.
- **TCP:** connection-oriented transport with ordered delivery.
- **UDP:** connectionless transport with lower protocol overhead.
- **Port:** identifies an application endpoint on a host.
- **HTTPS:** HTTP protected by TLS.

## Common service ports to recognise
| Port | Common service | Learning point |
|---:|---|---|
| 22 | SSH | Secure remote administration |
| 53 | DNS | Name resolution |
| 80 | HTTP | Web traffic without TLS |
| 443 | HTTPS | Web traffic protected by TLS |

## Defensive practices
- Keep network devices and software patched.
- Disable services that are not needed.
- Use strong authentication and MFA where available.
- Segment networks where appropriate.
- Monitor authorised logs and investigate anomalies.

## Practical exercise
Draw a diagram of your own home network using generic labels (router, laptop, phone). Do not publish public IP addresses, Wi-Fi passwords, MAC addresses, or other private details.
