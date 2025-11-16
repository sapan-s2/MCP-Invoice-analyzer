import requests
from typing import List
from models.invoice_model import Invoice, map_invoice



class ERPClient:
   """Client for interacting with the ERP system via REST API."""

   def __init__(self, base_url):
      self.base_url = base_url
      

   def fetch_invoices(self) -> List[Invoice]:
     url = f"{self.base_url}/invoices"
     response = requests.get(url, timeout=10)
     response.raise_for_status()
     data = response.json()
     return [map_invoice(item) for item in data]    
   
   def create_invoice(self, vendor: str, amount: float) -> Invoice:
      url = f"{self.base_url}/invoices"
      payload = {
         "vendor" : vendor,
         "amount" : amount
      }
      
      response = requests.post(url, json = payload, timeout = 10)
      response.raise_for_status()
      return response.json()    

