# ModelBench

Coding tasks for AI models, taken from real changes in brainage04's public repos. Each task gives a model the repo as it was before the change and a written request. Hidden tests decide whether the model's change works.

## Tasks

| Tasks | Repo | Language |
| --- | --- | --- |
| `gs-*` | [GifStudio](https://github.com/brainage04/GifStudio) | TypeScript |
| `se-*` | [SocialEmbedFixer](https://github.com/brainage04/SocialEmbedFixer) | TypeScript |
| `tm-*` | [Spotless](https://github.com/brainage04/Spotless), called TuneMesh in the tasks | Rust |
| `vm-*` | [VeinMiner](https://github.com/brainage04/VeinMiner) | Java |
| `xa-*` | [XAgeRestrictionFixer](https://github.com/brainage04/XAgeRestrictionFixer) | Java |

The tiers in `task.json` are S, M and F, from small to frontier. A task with `-v2` corrects the brief of the one it names in `supersedes`.

The fixes and the hidden tests are public in the repos themselves. A model that can search the web may find them, and a newer one may have been trained on them.

## Running a task

You need Python 3 and git, and what the task's repo builds with: Node for `gs-*` and `se-*`, Nix for `tm-*`, a JDK for `vm-*`, and Node, a JDK and the Android SDK for `xa-*`.

```sh
./bench.py prepare se-x-status-only-v2 /tmp/run/work
```

This prints the brief. Give it to the model, let it work in that folder and commit there. Keep this repo out of its reach. Then grade the last commit:

```sh
./bench.py grade se-x-status-only-v2 /tmp/run/work
```

Grading runs the commands in `task.json` on a copy of the work, so it runs code the model wrote.

## Files of a task

| File | Holds |
| --- | --- |
| `brief.md` | The request the model gets |
| `task.json` | The repo, the commits, the checks (`gate`) and the hidden test run (`grade`). `hidden` and `splice` name the files that `bench.py` takes from the fix |

## License

[MIT](LICENSE)
