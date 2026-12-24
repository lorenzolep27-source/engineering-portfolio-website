##  Self-Hosted Linux Server on a Spare Laptop

*I turned an old ASUS laptop into a secure, always-on home server to run my own projects. I learned Linux, networking and security from scratch along the way.*

## Goal

Learn how software is actually hosted, hands-on, without paying for cloud services.

## What I did

- **Built the server:** installed a minimised Ubuntu Server from a USB stick (flashed with balenaEtcher), keeping the install lean for a 16 GB machine.
- **Solved a hardware problem:** the laptop has no ethernet port, so I used a USB-C adaptor. I troubleshot a USB error (-71) until the connection was stable.
- **Locked it down:** key-only SSH with a passphrase-protected ed25519 key, password login disabled, and a `ufw` firewall. Machines on a network get probed constantly, so I secured it before running anything on it.
- **Deployed a real project:** my interday trading signals algorithm now runs as a Discord bot service on the server (deployed 30 Nov 2026).

## Outcome

- A working server that I manage entirely over SSH
- A live service running on hardware I set up myself
- Security habits I now apply to every machine I touch

## What I learned

- Linux basics: file permissions, services and logs
- Why security comes first when a machine is reachable on a network
- How to budget limited CPU and RAM across several projects

## Next

Secure remote access from outside my home network, then Docker containers to host this portfolio and my karaoke app.

**Tools:** Ubuntu Server · SSH · ufw · Python · Discord API · [GitHub repo](https://github.com/)