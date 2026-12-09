# Rebuilding the camera list

The scripts that made `index.html`'s camera list from each state's public camera feed.

1. Download feeds into a folder (e.g. `data/`): WSDOT KML (`https://www.wsdot.wa.gov/Traffic/api/HighwayCameras/kml.aspx` → `wa_cams2.js`),
   ODOT (`https://www.tripcheck.com/Scripts/map/data/cctvinventory.js` → `or_inv.js`), and
   `python3 fetch511.py 511.idaho.gov data/id_all.json` / `python3 fetch511.py udottraffic.utah.gov data/ut_all.json`.
2. `python3 build.py data cams.json` keeps cameras on the route; then `python3 trim.py cams.json cams2.json`.
3. `python3 prep.py cams2.json template.html ../index.html` writes the app.
