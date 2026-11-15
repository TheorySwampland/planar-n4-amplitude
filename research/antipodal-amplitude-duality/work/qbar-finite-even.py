"""Exact longitudinal-letter reduction of the finite weight-four even source."""

from collections import defaultdict, Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import json


def substitute(tensor, images):
    result = defaultdict(Fraction)
    for word, coefficient in tensor.items():
        for terms in product(*(images[letter].items() for letter in word)):
            value = coefficient
            for _, exponent in terms:
                value *= exponent
            result[tuple(letter for letter, _ in terms)] += value
    return {word:value for word,value in result.items() if value}


def main():
    directory = Path(__file__).resolve().parent
    source = json.loads((directory/"qbar-source-assembly.json").read_text())
    cyclic = json.loads((directory/"qbar-cyclic-relation.json").read_text())
    images = {index:{f"factor{index}":1} for index in range(21)}
    inverse = {f"factor{index}":{index:1} for index in range(21)}
    base = ["epsilon","u","v","1-u","1-v","1-w","w"]
    for index,name in enumerate(base):
        images[index] = {name:1}
        inverse[name] = {index:1}
    images[7] = {"1+tau":1,"1-u":-2,"x+u":1,"vx-w":1}
    images[8] = {"tau":1,"vx-uw":-1,"vx-w":1,"x+u":1}
    images[9] = {"x+u":1}
    images[10] = {"vx-w":1}
    images[11] = {"vx-uw":1}
    images[12] = {"gram":1}
    images[13] = {"tau+u":1,"1-u":-1,"x+u":1,"vx-w":1}
    images[14] = {"1+u*tau":1,"1-u":-1,"x+u":1,"vx-w":1}
    extra = {15:"u*tau+u+v",16:"u+(1-v)*tau",
             17:"u+(1-v)^2*tau",18:"u*tau+(u+v)^2"}
    for index,name in extra.items():
        images[index] = {name:1,"x+u":1,"vx-w":1}
        inverse[name] = {index:1,9:-1,10:-1}
    inverse.update({
        "tau":{8:1,11:1,9:-1,10:-1},
        "1+tau":{7:1,3:2,9:-1,10:-1},
        "tau+u":{13:1,3:1,9:-1,10:-1},
        "1+u*tau":{14:1,3:1,9:-1,10:-1},
        "x+u":{9:1},"vx-w":{10:1},"vx-uw":{11:1},"gram":{12:1},
    })
    conic = {"x+u","vx-w","vx-uw","gram","factor19","factor20"}
    result = {
        "scope":"Finite weight-four coefficients F0 only; no longitudinal integration",
        "old_alphabet":source["basis"],
        "substitution":{str(index):value for index,value in images.items()},
        "inverse_substitution":inverse,
        "new_affine_tau_letter":{
            "u*tau+u+v":{"kappa":"u","pole":"-(u+v)/u"},
            "u+(1-v)*tau":{"kappa":"1-v","pole":"-u/(1-v)"},
            "u+(1-v)^2*tau":{"kappa":"(1-v)^2","pole":"-u/(1-v)^2"},
            "u*tau+(u+v)^2":{"kappa":"u","pole":"-(u+v)^2/u"},
        },
        "component":{},
    }
    for name in ["even1","even2","even3","even4"]:
        if name == "even3":
            original = {tuple(word):Fraction(value)
                        for word,value in cyclic["component"]["0"]["symbol"]}
        else:
            original = {tuple(word):Fraction(value,source["common_denominator"])
                        for word,value in source["component_log_coefficient"][name]["0"]}
        reduced = substitute(original,images)
        if substitute(reduced,inverse) != original:
            raise ValueError(f"Letter reconstruction failed for {name}")
        conic_words = {word:value for word,value in reduced.items() if conic.intersection(word)}
        gram_words = {word:value for word,value in reduced.items() if "gram" in word}
        last = Counter(word[-1] for word in reduced)
        gram_position = Counter(position for word in gram_words for position,letter in enumerate(word) if letter == "gram")
        extra_position = {
            letter:dict(sorted(Counter(position for word in reduced
                                       for position,value in enumerate(word) if value == letter).items()))
            for letter in extra.values() if any(letter in word for word in reduced)
        }
        result["component"][name] = {
            "input_word_count":len(original),"word_count":len(reduced),
            "conic_word_count":len(conic_words),"gram_word_count":len(gram_words),
            "gram_position_count":dict(sorted(gram_position.items())),
            "new_affine_position_count":extra_position,
            "last_letter_count":dict(sorted(last.items())),
            "alphabet":sorted({letter for word in reduced for letter in word}),
            "reconstruction":True,
            "word":[[list(word),str(value)] for word,value in sorted(reduced.items())],
        }
    (directory/"qbar-finite-even.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({name:{key:value for key,value in item.items() if key != "word"}
                      for name,item in result["component"].items()},indent=2))


if __name__ == "__main__":
    main()
