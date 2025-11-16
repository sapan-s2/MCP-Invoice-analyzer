from models.invoice_model import Invoice
from typing import List
from collections import defaultdict

from erp_client import ERPClient

class InvoiceService:
    def __init__(self,erp_client: ERPClient):
     self.erp_client = erp_client

    def get_all_invoices(self) -> List[Invoice]:
       return self.erp_client.fetch_invoices()
    
    def top_vendors_by_spend(self, limit: int = 5) -> List[str]:
       invoices = self.get_all_invoices()
       total = defaultdict(float)

       for inv in invoices:
         try:
            inv.amount = float(inv.amount)
         except (ValueError, TypeError):
            inv.amount = 0.0
         total[inv.vendor] += inv.amount

       sorted_vendors = sorted(total.items(), key= lambda x : x[1], reverse= True)

       return sorted_vendors[:limit]  
           
      
    
    def summarize_invoices(self):
       invoices = self.get_all_invoices()
       total_amount =    sum(float(invoice.amount) for invoice in invoices)
       count_invoices = len(invoices)
       avg_invoice = total_amount/count_invoices
       return {
          "tatal_amount" : total_amount,
          "count": count_invoices,
          "average_invoice": avg_invoice
        }
     