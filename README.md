# Running AI Agents Securely on Kubernetes – companion repository

Files for the course **Running AI Agents Securely on Kubernetes** (German: *KI-Agenten sicher auf Kubernetes betreiben*)
by ITDrills. The course is being written; a folder is added here when its chapter has been tested in the lab.
It will be free to read on itdrills.com (English) and itdrills.de (German).

You treat AI agents as what they are to Kubernetes: workloads you do not trust. You build a small agent of your own in
plain Python, give it a tight set of permissions and tools, and then attack it to see which limits hold. No GPU, no cloud
account.

## The lab

| VM | Role | Runs |
|---|---|---|
| `agent1` (4 vCPU, 16 GB) | the office (label `itdrills.de/rolle=modell`) | k3s server, language model |
| `agent2` (4 vCPU, 8 GB) | the workshop (label `itdrills.de/rolle=werkstatt`) | k3s agent, AI agents, tool servers |

Day 0 builds the cluster and sets both labels. The manifests rely on them.

## Files

| Folder | Topic | Files |
|---|---|---|
| `tag00` | Preparation | Ollama on CPU; the same question without a tool, with a tool and with a tool result. `frage-kaputt.json` is the broken one from the diagnosis task |
| `tag01` | The first agent | the agent loop in about 75 lines, its deployment; `loesung/` adds a third tool, first with a weak and then with a better description |
| `tag02` | MCP server | packages on a read-only volume, tool server `lager.py` with four tools, the agent as an MCP client, requests for `curl`; `falsche-menge.json` is rejected on purpose |
| `tag03` | Identities | one ServiceAccount per role without a Kubernetes token, a minimal role, a one-hour token for a single audience; `zu-viel.yaml` grants too much on purpose, `falsch-kein-konto.yaml` is rejected on purpose |
| `tag04` | Network policies | default deny, then DNS, tool server and model opened one by one; `lager-falsch.yaml` is too open on purpose |
| `tag05` | Secrets | OpenBao values, a one-path policy, External Secrets with ServiceAccount login, the tool server reads the password from a file; `falscher-abholer.yaml` is refused on purpose |

The course explains every file step by step; the files are there to compare, not as a ready-made setup. Names and comments
are in German, as in the course.

**The first version of the agent is insecure on purpose.** It runs as root, has a Kubernetes token and can reach the
internet. The following chapters close these doors one by one. Use it only in the course lab.

**No keys or passwords are included.** You create all of them yourself. Never commit a key.

## Versions (checked 2026-12-27)

Ubuntu 24.04 · k3s v1.37.4+k3s1 · Helm 4.3.3 · Ollama 0.40.26 · Qwen3 1.7B · MCP Python SDK 2.4.1

Tested on x86-64 VMs.

## License

MIT
