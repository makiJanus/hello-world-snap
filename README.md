# Hello World Snap

Simple Python snap service that prints "Hello World {i}" every second.

## Development

```bash
sudo snapcraft pack
sudo snap install --devmode --dangerous hello-world-snap.snap
sudo snap logs hello-world-snap -f

sudo snap stop hello-world-snap
sudo snap stop --disable hello-world-snap
