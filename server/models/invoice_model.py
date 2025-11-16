from dataclasses import dataclass

@dataclass
class Invoice:
    id: str
    vendor: str
    amount: float
    createdAt: str

def map_invoice(raw: dict) -> Invoice:
     return Invoice(
          id = raw["id"],
          vendor= raw["vendor"],
          amount= raw["amount"],
          createdAt= raw["createdAt"]
     )
