# Maintain the MDKV manuscript

- Keep usage examples actionable with the locked MDKV CLI. When changing
  [validation](09_validation.md) or [export](10_search_export.md), check the
  claims against the [format guide](../format.md) and the corresponding
  package behavior.
- Use the [publication guide](../publication.md) for the native and pinned
  Template builds. The native builder composes the numbered sections and
  includes the [figure assets](figures/). Build to a temporary destination
  and use the guide's `mdkv validate` and `mdkv list-tracks` checks.
- For PDF and HTML, run the [figure preparation script](../../scripts/01_prepare_manuscript.py)
  in the detached `projects/working/mdkv` staging checkout through the pinned
  renderer, then run stages 03 and 04. Inspect the graphical abstract,
  multilingual examples, and rendered provenance before sharing the outputs.
