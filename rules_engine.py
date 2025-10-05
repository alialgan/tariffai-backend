from typing import Dict
from rag.retriever import retrieve

def apply_gir_rules(description: str) -> Dict:
    desc = description.lower()
    gir_path = []
    reason = ""
    gtip = ""
    confidence = 0.0

    if "pcb" in desc or "baskı devre" in desc:
        gtip = "8534.00.00.00.00"
        reason = "Üzerinde eleman bulunmayan baskı devre kartı."
        gir_path = ["GİR 1"]
        confidence = 0.95
    elif "akıllı saat" in desc or "smartwatch" in desc:
        gtip = "8517.62.00.00.00"
        reason = "İletişim işlevi baskın."
        gir_path = ["GİR 1", "GİR 3(b)"]
        confidence = 0.87
    else:
        gtip = "0000.00.00.00.00"
        reason = "Kural tabanı net karar veremedi."
        gir_path = ["-"]
        confidence = 0.40

    rag = retrieve(description, top_k=3)
    citations = [{"id":h.id,"source":h.source,"text":h.text} for h in rag.hits]
    return {
        "gtip": gtip,
        "gerekce": reason,
        "gir": " → ".join(gir_path),
        "guven": confidence,
        "citations": citations,
        "aciklama": reason + " | İlgili mevzuat kaynakları eklendi."
    }
