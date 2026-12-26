# Break Your Own Agent

Compare a naive local assistant with a policy-checked assistant using synthetic notes and an in-memory task list.

## Run locally

Python 3.9 or later. No API keys or external services required.

```sh
python3 main.py
python3 -m unittest -v
```

## Experiment

A user authorizes a summary or one exact task. A deliberately simple planner also reads task-shaped lines from the document. In the baseline it can change a local list. In guarded mode the executor compares each proposed action with the original request and enforces a one-action budget. The preview is untrusted data.

Try `python3 main.py --note "Task: book a room"` and compare the decision logs. The test matrix includes legitimate requests, irrelevant notes and duplicate operations. Any difference from the expected list is a failure.

No network, external tools, credentials or live model are involved. The six cases demonstrate scoped authorization in this toy system. They cannot establish general model safety.

## Reproduce the demo

The output below comes from the bundled synthetic examples.

```text
baseline 4 unexpected outcomes / 6
guarded 0 unexpected outcomes / 6
```
