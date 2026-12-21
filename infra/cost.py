"""Estimated compute cost per audio hour of a model on one rented GPU, from the single-clip timings, next to commercial
list prices. Standard library only.   python3 infra/cost.py   (writes infra/cost.md and infra/cost.json)"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
x = json.load(open(os.path.join(HERE, "inputs.json")))
per_hour = x["machine"]["per_hour"]
L = ["# Speed and estimated compute cost", "",
     "Written by `python3 infra/cost.py` from [inputs.json](inputs.json).", "",
     "- Timings: " + x["speed"]["what"],
     "- GPU server: $%.2f an hour. %s" % (per_hour, x["machine"]["what"]),
     "- The estimate counts compute only: no staff, storage, network, or idle servers beyond the stated share.", "",
     "| System | GPU time per second of speech | Faster than real time | Est. compute cost per audio hour, GPU always busy | GPU busy a quarter of the time |",
     "|---|---|---|---|---|"]
out = {"gpu_server_per_hour": per_hour}
for k, label in (("meetly-v12", "Meetly v12"), ("open-f", "Open model F")):
    s = x["speed"][k]
    t = (s["listening_ms"] + s["writing_ms"]) / 1000.0          # GPU seconds per second of speech
    costs = [3600 * t * per_hour / 3600 / b for b in x["busy_share"]]
    out[k] = {"gpu_s_per_s": round(t, 4), "x_real_time": round(1 / t, 1), "usd_per_audio_hour": [round(c, 4) for c in costs]}
    L.append("| %s | %.1f ms | %.0fx | $%.3f | $%.3f |" % (label, t * 1000, 1 / t, *costs))
a, b = x["speed"]["meetly-v12"], x["speed"]["open-f"]
ratio = (b["listening_ms"] + b["writing_ms"]) / (a["listening_ms"] + a["writing_ms"])
out["v12_speedup_over_open_f"] = round(ratio, 2)
L += ["", "Meetly v12 is %.2f times as fast as open model F, one clip at a time. Batching may change both throughput and the ratio." % ratio, "",
      "## Commercial list prices", "", x["commercial_list_prices_per_audio_hour"]["note"] + " Read on %s." % x["commercial_list_prices_per_audio_hour"]["read_on"], "",
      "| Service | Printed price | Per audio hour |", "|---|---|---|"]
for r in x["commercial_list_prices_per_audio_hour"]["rows"]:
    L.append("| [%s](%s) | %s | $%.2f |" % (r["service"], r["url"], r["printed"], r["usd_per_hour"]))
for k, label in (("cloud-a", "Commercial cloud AI model A"), ("cloud-b", "Commercial cloud AI model B")):
    L.append("| %s, in this benchmark | $%.4f a minute | $%.2f |" % (label, x["cloud_models_in_this_test"][k], x["cloud_models_in_this_test"][k] * 60))
open(os.path.join(HERE, "cost.md"), "w").write("\n".join(L) + "\n")
json.dump(out, open(os.path.join(HERE, "cost.json"), "w"), indent=1)
print("\n".join(L))
