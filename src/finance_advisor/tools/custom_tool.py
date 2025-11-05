from crewai.tools import BaseTool
from finance_advisor.tools.tool_helper import Helper

class RetirementInsightTool(BaseTool):
    name: str = "Retirement Insight Tool"
    description: str = "Fetches and analyzes financial content from a URL to summarize retirement-related metrics and provide advice."
    
    def _run(self, url: str) -> str:
        url = 'https://go.invoy.jp/how-to-invoice/%E9%80%80%E8%81%B7%E9%87%91%E3%81%AE%E5%8B%98%E5%AE%9A%E7%A7%91%E7%9B%AE%E3%81%AF4%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%81%A7%E6%B1%BA%E3%81%BE%E3%82%8B%EF%BC%81%E4%BB%95%E8%A8%B3%E3%81%8B%E3%82%89/'
        print(f"Fetching and analyzing financial content from: {url}")
        raw_text = Helper.fetch_text_from_url(url)
        if not raw_text:
            return "Failed to retrieve content from the URL."
        return raw_text
    

    
# class FinancialTxtParserTool(BaseTool):
#     name: str = "Financial Text Parser"
#     description: str = "日本語の財務データが記載された.txtファイルから退職金額を抽出します。"

#     def _run(self, file_path: str) -> dict:
#         with open(file_path, 'r', encoding='utf-8') as f:
#             content = f.read()

#         retirement_benefits = re.search(r"退職金[:：\s]+([\d,\.]+)", content)

#         return {
#             "退職金": float(retirement_benefits.group(1).replace(',', '')) if retirement_benefits else None
#         }


# class MetricCalculatorTool(BaseTool):
#     name: str = "Metric Calculator"
#     description: str = "抽出された退職金データをもとに簡易評価を行います。"

#     def _run(self, data: dict) -> str:
#         if data.get("退職金"):
#             amount = data["退職金"]
#             if amount >= 1000000:
#                 return f"退職金は {amount:,.0f} 円で、比較的高額です。"
#             else:
#                 return f"退職金は {amount:,.0f} 円で、平均的または低めです。"
#         return "退職金データが見つかりませんでした。"


# class FinancialQATool(BaseTool):
#     name: str = "Financial QA Tool"
#     description: str = "退職金に関する質問に答えます。"

#     def _run(self, metric_value: float, question: str) -> str:
#         if "多い" in question or "高い" in question:
#             if metric_value >= 1000000:
#                 return f"はい、退職金は {metric_value:,.0f} 円で高めです。"
#             else:
#                 return f"退職金は {metric_value:,.0f} 円で、それほど高くはありません。"
#         return f"退職金は {metric_value:,.0f} 円です。"



# from crewai.tools import BaseTool
# from finance_advisor.tools.tool_helper import Helper


# class VisionTool(BaseTool):
#     name: str = "Vision Tool"
#     description: str = "Analyzes a default picture to collect visual data and caption."
    

#     def _run(self) -> str:
#         # Path to the shelf.png image relative to the current working directory
#         image_path = 'images/shelf.jpg'
#         # Simulating image-to-text conversion
#         products_in_image = Helper.image2text(image_path)
#         return products_in_image

# # Activate it to include imag epath as argument
# class ImagePromptSchema(BaseModel):
#     """Input for Vision Tool."""
#     image_path_url: str = "The image path or URL."

# class VisionTool(BaseTool):
#     name: str = "Vision Tool"
#     description: str = "Analyzes a default picture to collect visual data and caption."
#     # Activate it to include imag epath as argument
#     args_schema: Type[BaseModel] = ImagePromptSchema

#     def _run(self, client, image_path_url: str) -> str:
#          # Simulating image-to-text conversion
#         products_in_image = Helper.image2text(image_path)
#         return products_in_image
