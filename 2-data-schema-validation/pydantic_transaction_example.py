from pydantic import BaseModel, Field, field_validator, model_validator
from typing import List, Optional
from datetime import datetime
from decimal import Decimal
import re

class TransactionBase(BaseModel):
    transaction_id: str = Field(..., min_length=10, max_length=50)
    amount: Decimal = Field(..., ge=Decimal('0.01'))
    timestamp: datetime

    @field_validator('transaction_id')
    @classmethod
    def validate_transaction_id(cls, v):
        if not re.match(r'^[A-Z]{2}\d{8}[A-Z]{2}$', v):
            raise ValueError('Invalid transaction ID format')
        return v

    @field_validator('timestamp')
    @classmethod
    def validate_timestamp(cls, v):
        if v > datetime.now():
            raise ValueError('Timestamp cannot be in the future')
        return v

class PaymentTransaction(TransactionBase):
    payment_method: str
    recipient: str

    @model_validator(mode='after')
    def check_payment_details(self):
        if self.payment_method == 'CASH' and self.amount > 10000:
            raise ValueError('Cash payments cannot exceed 10,000')
        return self

class RefundTransaction(TransactionBase):
    reason: str
    original_transaction_id: str

class TransactionBatch(BaseModel):
    batch_id: str
    transactions: List[TransactionBase]
    processed_at: Optional[datetime] = None

    model_config = {
        'populate_by_name': True,
        'json_encoders': {
            datetime: lambda v: v.isoformat(),
            Decimal: lambda v: float(v)
        }
    }

def process_transaction_batch(batch_data: dict):
    try:
        batch = TransactionBatch(**batch_data)
        # Simulate processing
        batch.processed_at = datetime.now()
        return batch.dict(by_alias=True)
    except ValueError as e:
        return f"Validation error: {str(e)}"

# Example usage
batch_data = {
    "batch_id": "BATCH001",
    "transactions": [
        {
            "transaction_id": "TX12345678AB",
            "amount": "100.50",
            "timestamp": "2023-05-15T14:30:00",
            "payment_method": "CARD",
            "recipient": "John Doe"
        },
        {
            "transaction_id": "RX87654321CD",
            "amount": "50.25",
            "timestamp": "2023-05-15T15:45:00",
            "reason": "Product return",
            "original_transaction_id": "TX12345678AB"
        }
    ]
}

result = process_transaction_batch(batch_data)
print(result)