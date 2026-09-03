Last-known-good tag: TBD-pre-deploy

az webapp deploy --name ... --src-path build-prev.tar --type static

Verify: curl https://<app>.azurewebsites.net/healthz