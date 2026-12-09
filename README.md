# App policies

Public policy pages for my apps, served by GitHub Pages at
https://owaisaslam92.github.io/app-policies/

| App | Privacy policy | Source |
|---|---|---|
| Invoice Maker: Estimate & Bill | [/invoice-maker/privacy/](https://owaisaslam92.github.io/app-policies/invoice-maker/privacy/) | `invoice-maker/docs/privacy-policy.md` in the private app repo |
| Estate Scribe | [estatescribe.online/privacy](https://estatescribe.online/privacy) (linked only) | Hosted by the Estate Scribe website (`PrivacyPolicy` page in EstateScribeMultiOrgFE); not copied here so there is only one version |

To update a policy, edit the Markdown in the app repo, then from this folder:

```
python build.py ../invoice-maker/docs/privacy-policy.md invoice-maker/privacy/index.html
```

Commit and push; the page updates in about a minute. Keep the URL path the same: it is in the app and in Play Console.
