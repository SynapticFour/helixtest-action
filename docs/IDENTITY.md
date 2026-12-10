# Who helixtest-action is for

A **thin GitHub Action** so a CI job can run the HelixTest **v0.1.7** release archive Synaptic Four publishes. Apache-2.0. Not sold. The default mode is `generic`: public GA4GH HTTP checks against URLs the job already has.

**Not for:** deploying Ferrum, issuing Passports, proving a stack you did not start in the same job.

HelixTest validates against the **published GA4GH OpenAPI** (vendored in HelixTest). Ferrum’s [utoipa dump](https://github.com/SynapticFour/Ferrum/blob/main/docs/openapi/ferrum.openapi.json) is an implementation map, not a second spec.
