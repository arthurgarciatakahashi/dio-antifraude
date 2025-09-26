from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentIntelligence.models import AnalyzeDocumentRequest
from utils.Config import Config

def analize_credit_card(card_url):
    try:
        credential = AzureKeyCredential(Config.KEY)
        document_intelligence_client = DocumentIntelligenceClient(Config.ENDPOINT, credential)

        card-info = document_intelligence_client.begin_analyze_document("prebuilt-creditcard", AnalyzeDocumentRequest(url_source=card_url))
        result = card_info.result()

        return result
    except Exception as ex:
        return None
