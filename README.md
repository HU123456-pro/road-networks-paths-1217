# Nearest dispatch hubs

All hubs enter the heap at distance zero. The lowest 13 bits of each heap integer store the node ID, leaving the upper bits for distance. Stale entries are skipped before counting, so parallel roads and zero-cost cycles cannot inflate the sum. Python integers keep long paths exact.

The sample returns `5 11`. With no roads, the result is the number of hubs followed by zero.

Computes the reachable count and sum of nearest-hub distances with one multi-source Dijkstra search per directed map.

Run `python3 -P -s main.py` with one file at `/input/<id>.in`. The answer goes to `/output/<id>.out`.

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/HU123456-pro/road-networks-paths-1217/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/HU123456-pro/road-networks-paths-1217/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
