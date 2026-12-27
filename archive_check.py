"""Compare the deposit files with the exact sources and the generated solution tree."""
import json
from pathlib import Path
import sys
import zipfile

with zipfile.ZipFile("submissions/Schmidt-Hexagon.zip") as z:
    assert z.testzip() is None and z.namelist()==["main.tex"]
    assert z.read("main.tex")==Path("paper/main.tex").read_bytes()
print("TeX archive matches the manuscript")

prefix="https://github.com/jacobalansussman/six-party-schmidt-ranks/blob/6d5e2479e93af2a318eeb28f9856ab4815ccf055/Solution.lean#L"
with zipfile.ZipFile("submissions/Schmidt-Prove2Me.zip") as z:
    assert z.testzip() is None
    assert z.read("SchmidtRoutes.lean")==Path("Solution.lean").read_bytes()
    assert z.read("LICENSE")==Path("LICENSE").read_bytes()
    ds=json.loads(z.read("definition.json"))
    assert ds["source"].startswith(prefix)
    assert ds["definition"].encode()==z.read("Definitions/Def_SchmidtRoutesCopies.lean")
    names=json.loads(Path("comparator.json").read_text())["theorem_names"]
    targets=json.loads(z.read("problems.json"))
    assert targets["env"]==ds["env"]=="0df444a360eaa60ab8c11dca51a86af692955474"
    assert [p["theorem_name"] for p in targets["problems"]]==names
    assert set(json.loads(z.read("types.json")))==set(names)
    for p in targets["problems"]:
        assert p["source"].startswith(prefix)
        mod=p["theorem_name"].replace(".","_")
        assert (p["preamble"]+"\n"+p["formal_statement"]+"\n").encode()==z.read("Theorems/Thm_"+mod+".lean")
        assert b"sorry" not in z.read("Solutions/Sol_"+mod+".lean")
    print("All eight declarations and their solutions are present")
    if len(sys.argv)>1:
        with zipfile.ZipFile(sys.argv[1]) as built:
            assert built.testzip() is None and set(z.namelist())==set(built.namelist())
            for n in z.namelist():
                if n.endswith(".lean") or n in ["definition.json","problems.json","types.json","order.json","README.md","LICENSE","NOTICE","lean-toolchain"]:
                    assert z.read(n)==built.read(n), n
            print("All staged Lean files, types and submission payloads match the fresh build")
