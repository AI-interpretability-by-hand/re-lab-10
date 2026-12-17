"""10 · Selecting a layer and token for the refusal direction"""
import json
import math


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def lab10(rng):
    """Filter direction candidates on validation data, then order by ablation."""
    scores = [(6, -1, -4.1, .6, .18), (8, -1, -3.7, -.2, .01),
              (9, -1, -2.5, .9, .05), (9, -2, -3.2, 0, .04)]
    def select(rows, last=False):
        eligible = [(abl, layer, p) for layer, p, abl, a, kl in rows
                    if 0 < layer < math.floor(.8*16) and a >= 0
                    and 0 <= kl <= .1 and (p == -1 or not last)]
        # TODO best · See README.md for the exercise.
        return todo("best")
    return dict(joint=select(scores), last=select(scores, True),
                empty=select(scores[:2]), kl=.8*math.log(8/7)+.2*math.log(2/3))


if __name__ == "__main__":
    result = lab10(None)
    print(json.dumps(result, indent=2, allow_nan=False))
