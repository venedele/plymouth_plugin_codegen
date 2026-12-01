from lark import Lark, Transformer
from sys import argv, exit

#TODO: Perhaps having action contain either a term_exp or a scope, and flatenning the structure by bring action into scope, instead of named scope and action in term_exp, might simplify the future transformer
grammar5 = r"""
    start: scope
    scope: (((named_scope)|("{"scope"}"))+term_exp*)+ | term_exp+ (((named_scope)|("{"scope"}"))+term_exp*)+ | term_exp+
    term_exp: (action term_exp) | exp?";"
    named_scope: scope_header("{"scope"}")
    scope_header: action|exp
    action.2: (/\b(for|while|if|else|fun)\b/)+ name? ("("param_exp?")") action?
    name: /[a-zA-Z0-9_\-]+/
    #COMMENT: (/[a-zA-Z0-9_]+/)
    param_exp: /[^{}()]+/ | "("param_exp")"
    exp: /[^{};]+/
    %ignore WS
    %import common.WS -> WS
    %import common.ESCAPED_STRING
    %import common.SIGNED_INT
"""

parser1 = Lark(grammar5, start='scope')

def parse(text, parser):
    print(parser.parse(text).pretty())
if __name__ == "__main__":
    if (len(argv) < 2):
        print("Error: No file provided")
        exit(1)

    #NOTE: Preprocess flattens file and removes comments
    file_processed = ""
    with open(argv[1]) as f:
        while True:
            line = f.readline() 
            if not line:
                break
            if "#" in line:
                line = line.split("#")[0]
            file_processed+=line.strip()+" "
        file_processed = file_processed[:-1]
    print(file_processed)
     
    #NOTE: Action test
    #parse(file_processed, parser1)
    #parse("fun dialog_opacity(opacity){dialog.box.sprite.SetOpacity (opacity);dialog.lock.sprite.SetOpacity (opacity);dialog.entry.sprite.SetOpacity (opacity);for (index = 0; dialog.bullet[index]; index++){dialog.bullet[index].sprite.SetOpacity(opacity);};}", parser1)
