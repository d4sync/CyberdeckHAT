"""Doc STEP nhieu khoi co ten (khong phai cay lap rap) -> {ten: cq.Shape}"""
import cadquery as cq
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
def read_named(path):
    d=TDocStd_Document(TCollection_ExtendedString("x")); r=STEPCAFControl_Reader(); r.SetNameMode(True)
    assert int(r.ReadFile(path))==1; r.Transfer(d)
    st=XCAFDoc_DocumentTool.ShapeTool_s(d.Main()); out={}
    def nm(l):
        a=TDataStd_Name(); return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else '?'
    def walk(l,loc,name):
        if st.IsReference_s(l):
            q=TDF_Label(); st.GetReferredShape_s(l,q); walk(q,loc*cq.Location(st.GetLocation_s(l)),nm(l) if nm(l)!='?' else nm(q)); return
        if st.IsAssembly_s(l):
            s=TDF_LabelSequence(); st.GetComponents_s(l,s)
            for i in range(1,s.Length()+1): walk(s.Value(i),loc,None)
            return
        n=name or nm(l); k=n; i=2
        while k in out: k=f'{n}#{i}'; i+=1
        out[k]=cq.Shape.cast(st.GetShape_s(l)).moved(loc)
    s=TDF_LabelSequence(); st.GetFreeShapes(s)
    for i in range(1,s.Length()+1): walk(s.Value(i),cq.Location(),None)
    return out
