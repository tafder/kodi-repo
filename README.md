# Miyakawa Kodi repo

Kodi source URL: https://tafder.github.io/kodi-repo/

Holds `repository.miyakawa` and Umbrella 6.8.03.1. That's Umbrella 6.8.03 plus a fix so AllDebrid's new
`debrid.it/dl?file=` links, which have no file extension, aren't skipped as "not a video".

To publish a new patched version: put the zip at `zips/<addon id>/<addon id>-<version>.zip`, copy its addon.xml next to it,
then run `python build_index.py`.

## Add-ons
- `plugin.video.miyakawa` (shown as **VicView**): a flat menu (In-Progress Shows, In-Progress Episodes, Next Episodes, Unfinished Movies, Search TV, Search Movies, Discover) that opens Umbrella's own Trakt lists.
