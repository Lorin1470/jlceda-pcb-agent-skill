import json, tempfile, unittest, zipfile
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from jlc_eda_pcb import parse

class ParserTests(unittest.TestCase):
    def test_minimal_epro2(self):
        records = [
            '{"type":"LAYER","ticket":1,"id":"[\\"LAYER\\",1]"}||{"layerType":"TOP","layerName":"Top Layer"}|',
            '{"type":"COMPONENT","id":"c1"}||{"partitionId":"","groupId":0,"layerId":1,"x":10,"y":20,"angle":90}|',
            '{"type":"ATTR","id":"a1"}||{"parentId":"c1","key":"Designator","value":"U1"}|',
            '{"type":"PAD","id":"p1"}||{"num":"1","centerX":1,"centerY":2,"layerId":1}|',
            '{"type":"PAD_NET","id":"[\\"PAD_NET\\",\\"c1\\",\\"1\\",\\"p1\\"]"}||{"padNet":"VCC"}|',
            '{"type":"NET","id":"[\\"NET\\",\\"VCC\\"]"}|||',
            '{"type":"LINE","id":"l1"}||{"netName":"VCC","layerId":1,"startX":0,"startY":0,"endX":3,"endY":4,"width":10}|',
            '{"type":"VIA","id":"v1"}||{"netName":"VCC","centerX":3,"centerY":4}|',
            '{"type":"POUR","id":"z1"}||{"netName":"GND","layerId":1,"path":[]}|',
            '{"type":"RULE","id":"r1"}||{"ruleContext":{"unit":"mm"}}|',
            '{"type":"RULE_SELECTOR","id":"s1"}|||',
        ]
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"t.epro2"
            with zipfile.ZipFile(p,"w") as z:
                z.writestr("project2.json", json.dumps({"title":"test"}))
                z.writestr("test.epru", "\n".join(records))
            b=parse(p)
        self.assertEqual(b["analysis"]["counts"]["pcb_components"],1)
        self.assertEqual(b["pcb"]["components"][0]["ref"],"U1")
        self.assertEqual(b["pcb"]["components"][0]["pads"][0]["net_name"],"VCC")
        self.assertEqual(b["pcb"]["tracks"][0]["length_native"],5.0)
        self.assertEqual(b["analysis"]["counts"]["layers"],1)

if __name__ == "__main__": unittest.main()
