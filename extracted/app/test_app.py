from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from core import normalize
def test_valid_deduplicated():
 import pandas as pd
 d=normalize(pd.DataFrame({"Email":["A@example.com","a@example.com","bad"],"Name":["A","dup","x"]}))
 assert len(d)==1 and d.iloc[0]["email"]=="a@example.com"
def test_email_column_required():
 import pandas as pd, pytest
 with pytest.raises(ValueError): normalize(pd.DataFrame({"name":["x"]}))
