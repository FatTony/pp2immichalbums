# pp2immichalbums
A small AI aided script to convert Photoprism albums to Immich V3 albums. I uses the APIs of PhotoPrism and Immich to read out the pictures used in each album and creates the same albums in Immich.
Tested with PhotoPrism Build 261029-963b58c50 and Immich v3.4.2.
<br><br>
Prerequisite:<br>
Immich must have already scanned the picures from the same path as used in Photoprism

Setup:<br>
Modify the lines to your configuration<br>
PP_URL = "http://<area>YOUR-PHOTOPRISM-URL:2342"<br>
PP_TOKEN = "YOUR_PHOTOPRISM_API_TOKEN" form Settings > Account > Apps and Devices <br><br>

IMMICH_URL = "http://<area>YOUR-IMMICH-URL:2283"<br>
IMMICH_API_KEY = "YOUR_IMMICH_API_KEY" from Account Settings > API Keys 
