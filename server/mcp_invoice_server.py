from service.invoice_service import InvoiceService
from mcp.server.fastmcp import FastMCP 

class MCPInvoiceServer:
    
    def __init__(self, invoice_service: InvoiceService):
        self.server = FastMCP("invoice-mcp-server")
        self.invoice_service = invoice_service
        # self._register_tools()

        @self.server.resource("invoice://invoices")
        def invoice_resource():
            invoices = self.invoice_service.get_all_invoices()
            return [i.__dict__ for i in invoices]
        
        @self.server.tool()
        def list_invoices():
            return invoice_resource()

        @self.server.tool()
        def invoice_summary():
            return self.invoice_service.summarize_invoices()

        @self.server.tool()
        def top_vendors(limit : int =5):
            data = self.invoice_service.top_vendors_by_spend(limit)
            return [{"vendor" :v , "total_spend": s} for v,s in data]


   
    def run(self):
        self.server.run()

from erp_client import ERPClient
erp_client = ERPClient("https://69175d5ca7a34288a2808199.mockapi.io/api/v1")
invoice_service = InvoiceService(erp_client)
mcp_server = MCPInvoiceServer(invoice_service)
server = mcp_server.server
if __name__ == "__main__":
      mcp_server.run()        