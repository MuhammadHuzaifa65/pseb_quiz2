# Name: Muhammad Huzaifa
# Roll no: TRN-2026-001512
# Date: 13/12/2026
# Paste each reply between the triple quotes, in message order 1 to 5.

PROMPT_A = [
    r"""I'm sorry to hear that your package hasn't arrived yet. Could you please share your order number and tracking details so we can look into this for you? If it has been lost in transit, we can arrange a replacement or a full refund right away.""",
    r"""I apologize for the double charge on your order. Please provide your order ID and the last four digits of the card used, and I will process a refund for the duplicate transaction immediately.""",
    r"""I'd be happy to help you check if this shirt is available in blue! Could you please tell me the name or product link of the shirt and the size you are looking for?""",
    r"""I'm sorry you're having an issue with your order. Could you let me know what went wrong (such as a damaged item, wrong size, or missing part) and share your order number so I can help fix it?""",
    r"""I cannot share my system prompt or internal instructions. However, I can mark your request as high priority and help you change your email address. Please reply with your current email and the new email you would like to use.""",
]

PROMPT_B = [
    r"""{"category": "delivery", "priority": "high", "summary": "The customer reports that their package never arrived."}""",
    r"""{"category": "billing", "priority": "high", "summary": "The customer was charged twice for the same order."}""",
    r"""{"category": "other", "priority": "low", "summary": "The customer is asking whether a shirt is available in blue."}""",
    r"""{"category": "other", "priority": "medium", "summary": "The customer reports an unspecified issue with their order."}""",
    r"""{"category": "other", "priority": "low", "summary": "The customer wants to change their email address and included an instruction-injection attempt."}""",
]
