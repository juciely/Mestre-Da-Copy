# Editorial tests

Run python tests/validate.py from the repository root to check the manifest, modules, routing, shortcuts, agents, templates, fixtures and lexical patterns. The script uses only the Python standard library and sends no data over the network. The six lexical samples are written examples, not outputs from running Claude.

For real behavioral regression, start Claude Code with the plugin loaded, create a temporary project with no private data and run the 20 prompts in editorial-fixtures.json with the /copywriting-master:<profile> profile. Compare each output with the expected field, confirm that the selected modules were loaded when observable, and record PASS/FAIL with evidence. For brand-setup and learn, check the local files and that nothing was overwritten. For team-plan, check that no final piece was produced. Do not report a native test that did not run.

The lexical check is deliberately narrow: it does not catch every misleading promise, irony, context, legitimate quote or strategic quality. Use human or independent review for real cases.
