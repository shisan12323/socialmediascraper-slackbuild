# SocialMediaScraper native SlackBuild

AI-assisted, original MIT packaging for the existing Node stdio MCP adapter.
[SocialMediaScraper](https://socialmediascraper.org/) · [API docs](https://socialmediascraper.org/docs/) · [20 scenario guides](https://github.com/aistudio12/socialmediascraper-mcp/blob/724ae6103d7f12b5212e3e60ad5399f2b64fd36e/docs/skills/index.md)

The [official upload](https://slackbuilds.org/submit/) accepted this six-file recipe on 2026-12-03. The exact filename `socialmediascraper-mcp.tar.gz` appeared in [the pending queue](https://slackbuilds.org/pending/). **Review is pending; this is not an official SBo index entry.** No duplicate upload is needed.

## A keyless installation on Slackware15.0 amd64

Install the existing SBo [nodejs24-bin](https://slackbuilds.org/repository/15.0/development/nodejs24-bin/) prerequisite first; it conflicts with other Node versions. Fetch every fixed URL in the recipe's `DOWNLOAD_x86_64` field into the recipe directory. The `.info` file provides MD5s required by SBo, `sources.sha256` additionally checks SHA256, and the unchanged npm shrinkwrap provides dependency integrity checks. Source and dependencies are not bundled in the upload.

```sh
git clone https://github.com/shisan12323/socialmediascraper-slackbuild.git
cd socialmediascraper-slackbuild/socialmediascraper-mcp
# Put all11 .info source files here; install nodejs24-bin first.
sudo bash socialmediascraper-mcp.SlackBuild
sudo installpkg /tmp/socialmediascraper-mcp-0.1.1-x86_64-1_SBo.tgz
socialmediascraper-mcp-check
```

The check uses synthetic local inputs, no API key, and forces paid execution off. It retains the original `HOMEBREW_MCP_PREVIEW_OK checks=18` marker; Homebrew is not used. An MCP host can execute `/usr/bin/socialmediascraper-mcp` over stdin/stdout. Its four tools are `search_operations`, `inspect_operation`, `preview_request`, and `execute_request`. GUI-host configuration has not been tested.

A synthetic search input is `{"query":"instagram profile","limit":3}`. Inspect a returned operation before providing its required parameters to `preview_request`. Output is dated request/catalog metadata, not an invented live data response.

The original development archive0.1.1, serverInfo0.1.0 and197-operation snapshot are unchanged. The MIT adapter is free software; real social-data execution is separately paid/default-off and requires the operator's account/key, prepaid access, explicit opt-in, price review and positive process budget. This budget is not an account billing cap. Verify current provider schemas/prices before execution. No credentials, credits, paid data, or new SDK are bundled.

## Actual native verification

[Successful run47080569310](https://github.com/shisan12323/socialmediascraper-slackbuild/actions/runs/47080569310), exact tested source `ed80cc51823c03b799eec6c2f3303c752a6c4ed8`:

- Slackware15.0 amd64 userspace from a pinned third-party rootfs, with current official stable patches applied to installed base names and required build tools. There were54 installed base packages and21 selected native patch/build packages. This runs with real Slackware pkgtools on a standard Ubuntu Docker kernel; it is **not a Slackware-kernel VM** or independent GPG trust audit.
- Actual SBo Node24.22.1 prerequisite build/install, npm11.19.1. The original prerequisite emits four zero-length-file warnings in npm/Python marker files; they remain in the log.
- Docker network disabled during recipe lint/build/package/install/stdin-out/uninstall. Official `sbolint` passed with no warnings; `sbopkglint` returned successfully in the checked native command sequence. Source downloads happen before this phase, so this is not a network-free source acquisition process.
- All13 original source hashes, all8 production dependency versions/license texts and byte-identical shrinkwrap/package-lock checked after installation. The reused hash helper's `VFOX_` marker is historical; no vfox is installed.
- Original18 stdio assertions executed as the actual ordinary `nobody` user, followed by native `removepkg` and launcher/source cleanup assertions. Same18 cases, not additional users or fabricated live responses.

Runs47079438211 and47080027754 stopped at format-only lint warnings and remain public. No provider/model/paid calls, GUI-host tests, alternate architectures or current-provider live contract validation were run. The six uploaded recipe files match the tested source exactly; their README retains its preparation-stage status sentence. The submission comments and this later online README record the subsequent completed test results. Source publication, native runtime verification, upload acceptance, upstream publication and database storage remain separate states.
