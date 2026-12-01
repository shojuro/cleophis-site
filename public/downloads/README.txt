The Windows installer is no longer kept here.
It is hosted in the Backblaze B2 bucket "cleophis-downloads-1" as CleophisSetup.msi:
https://download.cleophis.com/CleophisSetup.msi
(served through Cloudflare from https://f005.backblazeb2.com/file/cleophis-downloads-1/CleophisSetup.msi)
The address is set in lib/site.js (MSI_HREF); NEXT_PUBLIC_MSI_URL overrides it.
