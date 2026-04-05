"""
Midtrans comprehensive knowledge base.
Contains all documentation, API references, payment method guides,
JSON object schemas, status codes, and implementation examples.
"""

# =============================================================================
# OVERVIEW & GETTING STARTED
# =============================================================================

MIDTRANS_OVERVIEW = """
# Midtrans Payment Gateway Overview

Midtrans is an online payment gateway in Indonesia. It provides secure, reliable
payment processing for businesses. Midtrans supports multiple payment methods
including credit cards, bank transfers, e-wallets, QR payments, over-the-counter,
and cardless credit.

## Products

### 1. Snap (Recommended for Quick Integration)
- Pre-built payment UI hosted by Midtrans
- Supports all payment methods
- Minimal frontend development needed
- Backend: POST to create transaction token
- Frontend: Use Snap.js to display payment popup

### 2. Core API (Full Control)
- Direct API integration for custom payment flow
- Full control over UI/UX
- Requires more development effort
- Suitable for custom checkout experiences

### 3. Payment Link
- No-code payment solution
- Generate payment links via API or dashboard
- Share via email, chat, social media

### 4. Subscription API
- Recurring payment management
- Supports credit card and GoPay
- Automatic charge scheduling

### 5. Invoicing
- Create and manage invoices programmatically

## Environments

| Environment | Base URL | Dashboard |
|-------------|----------|-----------|
| Sandbox | https://api.sandbox.midtrans.com | https://dashboard.sandbox.midtrans.com |
| Production | https://api.midtrans.com | https://dashboard.midtrans.com |

## Authentication
- Uses HTTP Basic Auth
- Server Key as username, empty password
- Format: `Authorization: Basic base64({server_key}:)`
- Different keys for Sandbox and Production

## Key Concepts
- **Server Key**: Used for backend API calls (keep secret)
- **Client Key**: Used for frontend (Snap.js, tokenization)
- **Order ID**: Unique identifier for each transaction (your system)
- **Transaction ID**: Midtrans-generated unique ID
- **Notification URL**: Webhook endpoint for payment status updates
"""

# =============================================================================
# AUTHORIZATION
# =============================================================================

AUTHORIZATION_GUIDE = """
# Midtrans Authorization Guide

## Overview
Midtrans uses HTTP Basic Auth for API authentication. The Server Key is used as
the username with an empty password, encoded in Base64.

## Steps to Create Authorization Header

1. **Get Server Key** from Midtrans Dashboard:
   - Sandbox: https://dashboard.sandbox.midtrans.com/settings/config_info
   - Production: https://dashboard.midtrans.com/settings/config_info

2. **Format**: `{Server_Key}:` (note the colon after the key)

3. **Encode to Base64**: Encode the string from step 2

4. **Set Header**: `Authorization: Basic {base64_encoded_string}`

## Example

| Component | Value |
|-----------|-------|
| Server Key | SB-Mid-server-abc123cde456 |
| Basic Auth Format | SB-Mid-server-abc123cde456: |
| Base64 Encoded | U0ItTWlkLXNlcnZlci1hYmMxMjNjZGU0NTY6 |
| Authorization Header | Basic U0ItTWlkLXNlcnZlci1hYmMxMjNjZGU0NTY6 |

## Important Notes
- Always include `:` after the Server Key before Base64 encoding
- Sandbox and Production Server Keys are different
- Never expose Server Key in client-side code
- Server Key should be stored securely (environment variables)

## Code Examples

### Python
```python
import base64

server_key = "SB-Mid-server-abc123cde456"
auth_string = base64.b64encode(f"{server_key}:".encode()).decode()
headers = {
    "Authorization": f"Basic {auth_string}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}
```

### Node.js
```javascript
const serverKey = "SB-Mid-server-abc123cde456";
const authString = Buffer.from(`${serverKey}:`).toString("base64");
const headers = {
    "Authorization": `Basic ${authString}`,
    "Content-Type": "application/json",
    "Accept": "application/json"
};
```

### cURL
```bash
curl -X POST https://api.sandbox.midtrans.com/v2/charge \\
  -H "Authorization: Basic U0ItTWlkLXNlcnZlci1hYmMxMjNjZGU0NTY6" \\
  -H "Content-Type: application/json" \\
  -H "Accept: application/json"
```

### Go
```go
import "encoding/base64"

serverKey := "SB-Mid-server-abc123cde456"
authString := base64.StdEncoding.EncodeToString([]byte(serverKey + ":"))
// Use header: "Authorization": "Basic " + authString
```

### PHP
```php
$serverKey = "SB-Mid-server-abc123cde456";
$authString = base64_encode($serverKey . ":");
$headers = [
    "Authorization: Basic " . $authString,
    "Content-Type: application/json",
    "Accept: application/json"
];
```
"""

# =============================================================================
# HTTP REQUEST & HEADERS
# =============================================================================

HTTP_REQUEST_GUIDE = """
# Midtrans HTTP(S) Request Guide

## Base URLs
- **Sandbox**: `https://api.sandbox.midtrans.com`
- **Production**: `https://api.midtrans.com`

## Snap Base URLs
- **Sandbox**: `https://app.sandbox.midtrans.com`
- **Production**: `https://app.midtrans.com`

## Required Headers

| Header | Value | Description |
|--------|-------|-------------|
| Content-Type | application/json | Request data format |
| Accept | application/json | Expected response format |
| Authorization | Basic base64(server_key:) | Authentication |

## Optional Headers

| Header | Description | Example |
|--------|-------------|---------|
| Idempotency-Key | Prevent duplicate processing (max 46 chars) | UUID string |
| X-Payment-Locale | Language for payment pages (GoPay) | en-EN or id-ID |
| X-POP-ID | Merchant POP ID (conditional) | UUID string |

## Idempotency
- Use `Idempotency-Key` header for safe retries on POST requests
- Key lifetime: 5 minutes
- Returns same response for same key within lifetime
- Returns HTTP 202 if first request still processing
- Not supported for: Permata VA, CIMB Clicks, KlikBCA, Indomaret
- Recommended: Use UUID for key generation
- Generate new key for different operations on same transaction

## Request Size Limit
Maximum allowed HTTP(S) request size: **16KB**

## Snap Endpoints
- Create Transaction: `POST /snap/v1/transactions`
- Transaction Status: `GET /snap/v1/transactions/{order_id}/status`
"""

# =============================================================================
# API ENDPOINTS
# =============================================================================

API_ENDPOINTS = """
# Midtrans Core API Endpoints Reference

## Payment API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /v2/token | Get card payment token (client-side tokenization) |
| POST | /v2/charge | Create/charge a transaction |
| POST | /v2/capture | Capture pre-authorized card transaction |
| POST | /v2/{order_id}/cancel | Cancel a transaction |
| POST | /v2/{order_id}/expire | Expire a pending transaction |
| POST | /v2/{order_id}/refund | Refund a transaction (async) |
| POST | /v2/{order_id}/refund/online/direct | Direct refund (sync) |
| GET | /v2/{order_id}/status | Get transaction status |
| GET | /v2/{order_id}/status/b2b | Get B2B transaction status |

## Card Operations

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /v2/card/register | Register card for recurring |
| GET | /v2/point_inquiry/{token_id} | Check card reward points |
| GET | /v1/bins/{bin_number} | Get card BIN information |

## GoPay Tokenization

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /v2/pay/account | Create/link GoPay account |
| GET | /v2/pay/account/{account_id} | Get linked account status |
| POST | /v2/pay/account/{account_id}/unbind | Unbind GoPay account |
| GET | /v2/pay/account/{account_id}/promotion | Fetch promotions |

## Subscription API

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /v1/subscriptions | Create subscription |
| GET | /v1/subscriptions/{subscription_id} | Get subscription details |
| POST | /v1/subscriptions/{subscription_id}/disable | Disable subscription |
| POST | /v1/subscriptions/{subscription_id}/cancel | Cancel subscription |
| POST | /v1/subscriptions/{subscription_id}/enable | Enable subscription |
| PATCH | /v1/subscriptions/{subscription_id} | Update subscription |

## Snap API

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /snap/v1/transactions | Create Snap transaction token |

## Payment Link API
- Base URL Sandbox: `https://api.sandbox.midtrans.com`
- Base URL Production: `https://api.midtrans.com`

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /v1/payment-links | Create payment link |
| GET | /v1/payment-links/{order_id} | Get payment link details |
| DELETE | /v1/payment-links/{order_id} | Delete payment link |

## Invoicing API

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /v1/invoices | Create invoice |
| GET | /v1/invoices/{invoice_id} | Get invoice |
| PATCH | /v1/invoices/{invoice_id} | Void invoice |
"""

# =============================================================================
# SNAP API
# =============================================================================

SNAP_API_GUIDE = """
# Snap API Integration Guide

## Overview
Snap is Midtrans' pre-built payment page that simplifies payment integration.
You create a transaction token on your backend, then use Snap.js on your frontend
to display the payment popup.

## Flow
1. Customer clicks "Pay" on your site
2. Your backend calls Snap API to create transaction token
3. Your frontend uses Snap.js with the token to display payment popup
4. Customer completes payment
5. Midtrans sends notification to your webhook URL
6. Your backend processes the notification

## Backend: Create Transaction Token

### Endpoint
`POST https://app.sandbox.midtrans.com/snap/v1/transactions`

### Request Headers
```
Content-Type: application/json
Accept: application/json
Authorization: Basic {base64(server_key:)}
```

### Minimal Request Body
```json
{
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  }
}
```

### Full Request Body
```json
{
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "item_details": [
    {
      "id": "ITEM-1",
      "price": 50000,
      "quantity": 2,
      "name": "Midtrans Bear",
      "brand": "Midtrans",
      "category": "Toys",
      "merchant_name": "Toko Online"
    }
  ],
  "customer_details": {
    "first_name": "Budi",
    "last_name": "Utomo",
    "email": "budi.utomo@example.com",
    "phone": "081223323423",
    "billing_address": {
      "first_name": "Budi",
      "last_name": "Utomo",
      "email": "budi.utomo@example.com",
      "phone": "081223323423",
      "address": "Jl. Sudirman No. 1",
      "city": "Jakarta",
      "postal_code": "10120",
      "country_code": "IDN"
    },
    "shipping_address": {
      "first_name": "Budi",
      "last_name": "Utomo",
      "email": "budi.utomo@example.com",
      "phone": "081223323423",
      "address": "Jl. Sudirman No. 1",
      "city": "Jakarta",
      "postal_code": "10120",
      "country_code": "IDN"
    }
  },
  "enabled_payments": ["credit_card", "gopay", "bank_transfer"],
  "credit_card": {
    "secure": true
  },
  "callbacks": {
    "finish": "https://yoursite.com/finish"
  }
}
```

### Response
```json
{
  "token": "66e4fa55-fdac-4ef9-91b5-733b97d1b862",
  "redirect_url": "https://app.sandbox.midtrans.com/snap/v2/vtweb/66e4fa55-fdac-4ef9-91b5-733b97d1b862"
}
```

## Frontend: Snap.js Integration

### Include Snap.js
```html
<!-- Sandbox -->
<script src="https://app.sandbox.midtrans.com/snap/snap.js"
        data-client-key="SB-Mid-client-xxxx"></script>

<!-- Production -->
<script src="https://app.midtrans.com/snap/snap.js"
        data-client-key="Mid-client-xxxx"></script>
```

### Open Snap Popup
```javascript
snap.pay('TRANSACTION_TOKEN', {
  onSuccess: function(result) {
    console.log('Payment success:', result);
    // Handle success
  },
  onPending: function(result) {
    console.log('Payment pending:', result);
    // Handle pending
  },
  onError: function(result) {
    console.log('Payment error:', result);
    // Handle error
  },
  onClose: function() {
    console.log('Customer closed popup without finishing');
  }
});
```

### Embed Snap (Alternative)
```javascript
snap.embed('TRANSACTION_TOKEN', {
  embedId: 'snap-container',
  onSuccess: function(result) { /* ... */ },
  onPending: function(result) { /* ... */ },
  onError: function(result) { /* ... */ },
  onClose: function() { /* ... */ }
});
```

## Full Integration Examples

### Python (Flask)
```python
import base64, json, requests
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

SERVER_KEY = "SB-Mid-server-xxxx"
CLIENT_KEY = "SB-Mid-client-xxxx"
SNAP_URL = "https://app.sandbox.midtrans.com/snap/v1/transactions"

@app.route("/create-transaction", methods=["POST"])
def create_transaction():
    data = request.json
    payload = {
        "transaction_details": {
            "order_id": data["order_id"],
            "gross_amount": data["amount"]
        },
        "customer_details": {
            "first_name": data.get("first_name", ""),
            "email": data.get("email", ""),
            "phone": data.get("phone", "")
        }
    }
    auth = base64.b64encode(f"{SERVER_KEY}:".encode()).decode()
    headers = {
        "Authorization": f"Basic {auth}",
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    response = requests.post(SNAP_URL, json=payload, headers=headers)
    return jsonify(response.json())

@app.route("/notification", methods=["POST"])
def notification():
    data = request.json
    order_id = data.get("order_id")
    status = data.get("transaction_status")
    fraud = data.get("fraud_status")

    if status == "capture":
        if fraud == "accept":
            # Payment successful
            pass
    elif status == "settlement":
        # Payment settled
        pass
    elif status in ("cancel", "deny", "expire"):
        # Payment failed
        pass
    elif status == "pending":
        # Waiting for payment
        pass
    return jsonify({"status": "ok"})
```

### Node.js (Express)
```javascript
const express = require('express');
const midtransClient = require('midtrans-client');

const app = express();
app.use(express.json());

const snap = new midtransClient.Snap({
  isProduction: false,
  serverKey: 'SB-Mid-server-xxxx',
  clientKey: 'SB-Mid-client-xxxx'
});

app.post('/create-transaction', async (req, res) => {
  const { order_id, amount, first_name, email, phone } = req.body;
  const parameter = {
    transaction_details: { order_id, gross_amount: amount },
    customer_details: { first_name, email, phone }
  };
  const transaction = await snap.createTransaction(parameter);
  res.json(transaction);
});

app.post('/notification', async (req, res) => {
  const notification = await snap.transaction.notification(req.body);
  const { order_id, transaction_status, fraud_status } = notification;

  if (transaction_status === 'capture' && fraud_status === 'accept') {
    // Payment successful
  } else if (transaction_status === 'settlement') {
    // Payment settled
  } else if (['cancel', 'deny', 'expire'].includes(transaction_status)) {
    // Payment failed
  }
  res.json({ status: 'ok' });
});

app.listen(3000);
```

## Snap Preference API
You can customize which payment methods appear:
```json
{
  "enabled_payments": [
    "credit_card", "bca_va", "bni_va", "bri_va",
    "permata_va", "other_va", "gopay", "shopeepay",
    "indomaret", "alfamart", "akulaku", "kredivo"
  ]
}
```

Or exclude specific methods:
```json
{
  "disabled_payments": ["credit_card"]
}
```
"""

# =============================================================================
# CHARGE TRANSACTION
# =============================================================================

CHARGE_TRANSACTION_GUIDE = """
# Charge Transaction API (Core API)

## Endpoint
`POST https://api.sandbox.midtrans.com/v2/charge`

## Headers
```
Content-Type: application/json
Accept: application/json
Authorization: Basic {base64(server_key:)}
```

## Request Body Structure
The request body varies by payment method. Common fields:

```json
{
  "payment_type": "<payment_method>",
  "transaction_details": {
    "order_id": "unique-order-id",
    "gross_amount": 100000
  },
  "customer_details": {
    "first_name": "Budi",
    "last_name": "Utomo",
    "email": "budi@example.com",
    "phone": "081223323423"
  },
  "item_details": [
    {
      "id": "item-1",
      "price": 50000,
      "quantity": 2,
      "name": "Product Name"
    }
  ],
  "custom_field1": "optional field 1",
  "custom_field2": "optional field 2",
  "custom_field3": "optional field 3",
  "custom_expiry": {
    "order_time": "2024-01-01 12:00:00 +0700",
    "expiry_duration": 60,
    "unit": "minute"
  },
  "metadata": {
    "any_key": "any_value"
  }
}
```

## Additional Features

### Custom Fields
- 3 string fields (max 255 chars each)
- Configure labels in MAP dashboard: Settings > General > Interface
- Included in notification webhook

### Custom Expiry
- Set deadline for pending payments
- Units: second, minute, hour, day
- Max varies by payment: QRIS/ShopeePay=5 days, GoPay=7 days

### Metadata
- Free-form JSON object
- Retrieved via Get Status or notifications
- Can be used for fraud detection rules

## Response Structure (Success)
```json
{
  "status_code": "201",
  "status_message": "Success, Credit Card transaction is successful",
  "transaction_id": "1a1a1a-2b2b-3c3c-4d4d-5e5e5e5e5e5e",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "credit_card",
  "transaction_time": "2024-01-01 12:00:00",
  "transaction_status": "capture",
  "fraud_status": "accept"
}
```
"""

# =============================================================================
# PAYMENT METHODS
# =============================================================================

PAYMENT_METHODS_LIST = """
# Midtrans Supported Payment Methods

## Credit/Debit Card
- **payment_type**: `credit_card`
- Supports: Visa, Mastercard, JCB, Amex
- Features: 3DS, Installment, Pre-auth, One-Click, Two-Click, BIN Promo, Points

## Bank Transfer (Virtual Account)
| Bank | payment_type | bank field |
|------|-------------|------------|
| BCA | bank_transfer | bca |
| BNI | bank_transfer | bni |
| BRI | bank_transfer | bri |
| Mandiri | echannel | (uses echannel object) |
| Permata | bank_transfer | permata |
| CIMB | bank_transfer | cimb |

## E-Wallet
| Wallet | payment_type |
|--------|-------------|
| GoPay | gopay |
| ShopeePay | shopeepay |
| QRIS | qris |
| OVO | ovo |
| DANA | dana (via Snap) |

## Over the Counter
| Store | payment_type |
|-------|-------------|
| Indomaret | cstore (store: "indomaret") |
| Alfamart | cstore (store: "alfamart") |

## Cardless Credit
| Provider | payment_type |
|----------|-------------|
| Akulaku | akulaku |
| Kredivo | kredivo |

## Others
- Google Pay: via credit_card with google_pay channel
"""

PAYMENT_METHOD_DETAILS = {
    "credit_card": """
# Credit Card Payment Integration

## Charge Request
```json
{
  "payment_type": "credit_card",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "credit_card": {
    "token_id": "<token from Get Token API>",
    "authentication": true
  }
}
```

## Flow
1. **Frontend**: Collect card data using MidtransNew3ds.getCardToken()
2. **Backend**: Send charge request with token_id
3. If 3DS required: redirect customer to `redirect_url` from response
4. After 3DS: Midtrans sends notification

## Get Token (Frontend/Client-side)
```
GET https://api.sandbox.midtrans.com/v2/token?
  client_key={client_key}&
  card_number=4811111111111114&
  card_exp_month=01&
  card_exp_year=2025&
  card_cvv=123
```

Response:
```json
{
  "status_code": "200",
  "status_message": "Credit card token is created as Token ID.",
  "token_id": "481111-1114-77328ff4-eba9-4201-b31a-1a29e6b9e882",
  "hash": "481111-1114-xxxx"
}
```

## 3D Secure (3DS) - Recommended
Add `"authentication": true` in credit_card object to enable 3DS.
Response will include `redirect_url` for 3DS verification.

## Pre-Authorization
```json
{
  "payment_type": "credit_card",
  "transaction_details": { "order_id": "ORDER-101", "gross_amount": 100000 },
  "credit_card": {
    "token_id": "<token>",
    "authentication": true,
    "type": "authorize"
  }
}
```
Then capture later: `POST /v2/{order_id}/capture`

## One-Click (Recurring)
1. First charge with `"save_token_id": true`
2. Save `saved_token_id` from response
3. Subsequent charges use saved_token_id as token_id

## Two-Click
1. First charge with `"save_token_id": true`
2. Save `saved_token_id`
3. Subsequent: Get new token with saved_token_id + CVV, then charge

## Installment
```json
{
  "credit_card": {
    "token_id": "<token>",
    "authentication": true,
    "installment": {
      "required": true,
      "terms": {
        "bni": [3, 6, 12],
        "mandiri": [3, 6, 12],
        "bca": [3, 6, 12]
      }
    }
  }
}
```

## BIN Promo
```json
{
  "credit_card": {
    "token_id": "<token>",
    "authentication": true,
    "bank": "bni",
    "bins": ["48111111", "5211111"]
  }
}
```

## Capture Transaction (Pre-auth)
```
POST /v2/{order_id}/capture
{
  "transaction_id": "<transaction_id>",
  "gross_amount": 100000
}
```

## Sandbox Test Cards
| Card Number | Description |
|-------------|-------------|
| 4811 1111 1111 1114 | Visa - success |
| 5211 1111 1111 1117 | Mastercard - success |
| 4911 1111 1111 1113 | Visa - challenge by FDS |
| 4511 1111 1111 1117 | Visa - deny by FDS |
| 4411 1111 1111 1118 | Visa - Expire |

CVV: Any 3 digits, Exp: Any future date
""",

    "gopay": """
# GoPay Payment Integration

## Charge Request
```json
{
  "payment_type": "gopay",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "gopay": {
    "enable_callback": true,
    "callback_url": "https://yourapp.com/gopay-callback"
  }
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "GoPay transaction is created",
  "transaction_id": "xxxx-xxxx-xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "gopay",
  "transaction_time": "2024-01-01 12:00:00",
  "transaction_status": "pending",
  "actions": [
    {
      "name": "generate-qr-code",
      "method": "GET",
      "url": "https://api.sandbox.midtrans.com/v2/gopay/xxxx/qr-code"
    },
    {
      "name": "deeplink-redirect",
      "method": "GET",
      "url": "gojek://gopay/merchanttransfer?tref=xxxx"
    },
    {
      "name": "get-status",
      "method": "GET",
      "url": "https://api.sandbox.midtrans.com/v2/xxxx/status"
    },
    {
      "name": "cancel",
      "method": "POST",
      "url": "https://api.sandbox.midtrans.com/v2/xxxx/cancel"
    }
  ]
}
```

## Integration Options
1. **QR Code**: Use `generate-qr-code` action URL to display QR
2. **Deep Link**: Use `deeplink-redirect` to open GoPay app directly
3. **Callback URL**: Customer redirected after payment in GoPay app

## GoPay Tokenization (Account Linking)
For recurring/one-click GoPay payments.

### Step 1: Create Pay Account (Link)
```json
POST /v2/pay/account
{
  "payment_type": "gopay",
  "gopay_partner": {
    "phone_number": "81234567890",
    "country_code": "62",
    "redirect_url": "https://yourapp.com/gopay-linking-finish"
  }
}
```

### Step 2: Get Account Status
```
GET /v2/pay/account/{account_id}
```

### Step 3: Charge with Token
```json
{
  "payment_type": "gopay",
  "transaction_details": { "order_id": "ORDER-101", "gross_amount": 100000 },
  "gopay": {
    "account_id": "<account_id>",
    "payment_option_token": "<payment_option_token>"
  }
}
```

### Step 4: Unbind
```
POST /v2/pay/account/{account_id}/unbind
```

## Max Expiry
- GoPay: 7 days maximum
""",

    "qris": """
# QRIS Payment Integration

## Charge Request
```json
{
  "payment_type": "qris",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "qris": {
    "acquirer": "gopay"
  }
}
```

## Acquirer Options
- `gopay` (Default)
- `airpay` (Shopee / ShopeePay)

## Response
```json
{
  "status_code": "201",
  "status_message": "QRIS transaction is created",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "qris",
  "transaction_status": "pending",
  "actions": [
    {
      "name": "generate-qr-code",
      "method": "GET",
      "url": "https://api.sandbox.midtrans.com/v2/qris/xxxx/qr-code"
    }
  ]
}
```

## Integration
1. Get the QR code image from the `generate-qr-code` action URL
2. Display the QR code for customer to scan with any QRIS-compatible app
3. Listen for webhook notification for payment confirmation

## Notes
- QRIS with ShopeePay acquirer: max expiry 5 days
- QRIS with GoPay acquirer: max expiry 7 days
- QRIS supports all QRIS-compatible e-wallets in Indonesia
""",

    "shopeepay": """
# ShopeePay Payment Integration

## Charge Request
```json
{
  "payment_type": "shopeepay",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "shopeepay": {
    "callback_url": "https://yourapp.com/shopeepay-callback"
  }
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "ShopeePay transaction is created",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "shopeepay",
  "transaction_status": "pending",
  "actions": [
    {
      "name": "deeplink-redirect",
      "method": "GET",
      "url": "https://wsa.wallet.airpay.co.id/universal-link/wallet/pay?..."
    }
  ]
}
```

## Integration
1. Redirect customer to `deeplink-redirect` URL 
2. Customer approves payment in Shopee app
3. Customer redirected back to your `callback_url`
4. Confirm payment via webhook notification

## Max Expiry: 5 days
""",

    "bca_va": """
# BCA Virtual Account Payment Integration

## Charge Request
```json
{
  "payment_type": "bank_transfer",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "bank_transfer": {
    "bank": "bca",
    "va_number": "12345678901",
    "free_text": {
      "inquiry": [
        { "en": "Payment for Order 101", "id": "Pembayaran Order 101" }
      ],
      "payment": [
        { "en": "Thank you", "id": "Terima kasih" }
      ]
    },
    "bca": {
      "sub_company_code": "00000"
    }
  }
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "Success, Bank Transfer transaction is created",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "bank_transfer",
  "transaction_time": "2024-01-01 12:00:00",
  "transaction_status": "pending",
  "va_numbers": [
    {
      "bank": "bca",
      "va_number": "12345678901"
    }
  ]
}
```

## Notes
- `va_number` is optional; Midtrans auto-generates if not provided
- Custom VA max length varies by bank
- Display VA number and amount to customer for payment at ATM/mobile banking
""",

    "bni_va": """
# BNI Virtual Account Payment Integration

## Charge Request
```json
{
  "payment_type": "bank_transfer",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "bank_transfer": {
    "bank": "bni",
    "va_number": "12345678"
  }
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "Success, Bank Transfer transaction is created",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "bank_transfer",
  "transaction_status": "pending",
  "va_numbers": [
    {
      "bank": "bni",
      "va_number": "8578000012345678"
    }
  ]
}
```
""",

    "bri_va": """
# BRI Virtual Account Payment Integration

## Charge Request
```json
{
  "payment_type": "bank_transfer",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "bank_transfer": {
    "bank": "bri",
    "va_number": "12345678901"
  }
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "Success, Bank Transfer transaction is created",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "bank_transfer",
  "transaction_status": "pending",
  "va_numbers": [
    {
      "bank": "bri",
      "va_number": "880812345678901"
    }
  ]
}
```
""",

    "permata_va": """
# Permata Virtual Account Payment Integration

## Charge Request
```json
{
  "payment_type": "bank_transfer",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "bank_transfer": {
    "bank": "permata",
    "va_number": "1234567890"
  }
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "Success, Bank Transfer transaction is created",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "bank_transfer",
  "transaction_status": "pending",
  "permata_va_number": "8778001234567890"
}
```

## Note
Permata VA number is returned in `permata_va_number` field (not in `va_numbers` array).
""",

    "mandiri_bill": """
# Mandiri Bill Payment Integration

## Charge Request
```json
{
  "payment_type": "echannel",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "echannel": {
    "bill_info1": "Payment:",
    "bill_info2": "Online purchase",
    "bill_info3": "Order ID:",
    "bill_info4": "ORDER-101",
    "bill_info5": "Amount:",
    "bill_info6": "100000",
    "bill_info7": "Thank you",
    "bill_info8": "for your purchase"
  }
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "Success, Mandiri Bill transaction is created",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "echannel",
  "transaction_status": "pending",
  "bill_key": "778877001234",
  "biller_code": "70012"
}
```

## Customer Payment
Customer pays at Mandiri ATM/mobile banking using:
- **Biller Code**: from response `biller_code` 
- **Bill Key**: from response `bill_key`
""",

    "cimb_va": """
# CIMB Virtual Account Payment Integration

## Charge Request
```json
{
  "payment_type": "bank_transfer",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "bank_transfer": {
    "bank": "cimb",
    "va_number": "1234567890"
  }
}
```

## Response
```json
{
  "status_code": "201", 
  "status_message": "Success, Bank Transfer transaction is created",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "bank_transfer",
  "transaction_status": "pending",
  "va_numbers": [
    {
      "bank": "cimb",
      "va_number": "1234567890"
    }
  ]
}
```
""",

    "ovo": """
# OVO Payment Integration

## Charge Request
```json
{
  "payment_type": "ovo",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "customer_details": {
    "phone": "08123456789"
  }
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "OVO transaction is created",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "ovo",
  "transaction_status": "pending"
}
```

## Notes
- OVO sends push notification to customer's OVO app
- Customer approves payment in OVO app
- Phone number in customer_details is REQUIRED for OVO
- No redirect needed; payment confirmed via push notification
""",

    "indomaret": """
# Indomaret Payment Integration

## Charge Request
```json
{
  "payment_type": "cstore",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "cstore": {
    "store": "indomaret",
    "message": "Payment for Order 101"
  }
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "Success, transaction is successful",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "cstore",
  "transaction_status": "pending",
  "payment_code": "0123456789012"
}
```

## Customer Payment
Customer goes to Indomaret store and provides the `payment_code` to the cashier.
""",

    "alfamart": """
# Alfamart Payment Integration

## Charge Request
```json
{
  "payment_type": "cstore",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "cstore": {
    "store": "alfamart",
    "alfamart_free_text_1": "Payment for Order 101",
    "alfamart_free_text_2": "Thank you",
    "alfamart_free_text_3": ""
  }
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "Success, transaction is successful",
  "transaction_id": "xxxx", 
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "cstore",
  "transaction_status": "pending",
  "payment_code": "0123456789012"
}
```

## Customer Payment
Customer goes to Alfamart store and provides the `payment_code` to the cashier.
""",

    "akulaku": """
# Akulaku PayLater Integration

## Charge Request
```json
{
  "payment_type": "akulaku",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  }
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "Success, Akulaku transaction is created",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "akulaku",
  "transaction_status": "pending",
  "redirect_url": "https://akulaku.com/..."
}
```

## Flow
1. Charge via API
2. Redirect customer to `redirect_url`
3. Customer completes payment on Akulaku page
4. Midtrans sends notification to your webhook
""",

    "kredivo": """
# Kredivo Payment Integration

## Charge Request  
```json
{
  "payment_type": "kredivo",
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  },
  "customer_details": {
    "first_name": "Budi",
    "last_name": "Utomo",
    "email": "budi@example.com",
    "phone": "081223323423"
  },
  "item_details": [
    {
      "id": "item-1",
      "price": 100000,
      "quantity": 1,
      "name": "Product Name"
    }
  ]
}
```

## Response
```json
{
  "status_code": "201",
  "status_message": "Success, Kredivo transaction is created",
  "transaction_id": "xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "kredivo",
  "transaction_status": "pending",
  "redirect_url": "https://kredivo.com/..."
}
```

## Flow
1. Charge via API (item_details required)
2. Redirect customer to `redirect_url`
3. Customer approves on Kredivo page
4. Midtrans sends notification

## Notes
- `item_details` is REQUIRED for Kredivo
- Customer must have Kredivo account
"""
}

# =============================================================================
# JSON OBJECT SCHEMAS
# =============================================================================

JSON_OBJECT_SCHEMAS = {
    "transaction_details": """
# Transaction Details Object

Required in every Charge/Snap request.

```json
{
  "transaction_details": {
    "order_id": "ORDER-101",
    "gross_amount": 100000
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| order_id | String(50) | Yes | Unique order ID from your system. Cannot be reused if already associated with a completed transaction. |
| gross_amount | Integer | Yes | Total transaction amount (IDR, no decimals for most) |

## Notes
- `order_id` must be unique per transaction
- `gross_amount` must match sum of `item_details.price * item_details.quantity` if `item_details` provided
- Cannot reuse an order_id of a successful/settled/captured transaction
""",

    "customer_details": """
# Customer Details Object

Optional but recommended for fraud detection and notifications.

```json
{
  "customer_details": {
    "first_name": "Budi",
    "last_name": "Utomo",
    "email": "budi@example.com",
    "phone": "081223323423",
    "billing_address": {
      "first_name": "Budi",
      "last_name": "Utomo",
      "email": "budi@example.com",
      "phone": "081223323423",
      "address": "Jl. Sudirman No. 1",
      "city": "Jakarta",
      "postal_code": "10120",
      "country_code": "IDN"
    },
    "shipping_address": {
      "first_name": "Budi",
      "last_name": "Utomo",
      "email": "budi@example.com",
      "phone": "081223323423",
      "address": "Jl. Sudirman No. 1",
      "city": "Jakarta",
      "postal_code": "10120",
      "country_code": "IDN"
    },
    "customer_details_required_fields": ["email", "first_name", "phone"]
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| first_name | String(255) | No | Customer first name |
| last_name | String(255) | No | Customer last name |
| email | String(255) | No | Customer email |
| phone | String(255) | No | Customer phone (E.164 recommended) |
| billing_address | Object | No | Billing address details |
| shipping_address | Object | No | Shipping address details |
| customer_details_required_fields | Array | No | Fields to require in Snap UI |

### Address Object Fields
| Field | Type | Description |
|-------|------|-------------|
| first_name | String(255) | First name |
| last_name | String(255) | Last name |
| email | String(255) | Email |
| phone | String(255) | Phone |
| address | String(255) | Full street address |
| city | String(255) | City name |
| postal_code | String(10) | Postal/ZIP code |
| country_code | String(3) | ISO 3166-1 alpha-3 (e.g., IDN) |
""",

    "item_details": """
# Item Details Object

Optional line items for the transaction. Sum of (price * quantity) must equal gross_amount.

```json
{
  "item_details": [
    {
      "id": "ITEM-1",
      "price": 50000,
      "quantity": 2,
      "name": "Midtrans Bear",
      "brand": "Midtrans",
      "category": "Toys",
      "merchant_name": "Toko Online",
      "url": "https://yoursite.com/products/ITEM-1"
    }
  ]
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | String(50) | No | Item identifier |
| price | Integer | Yes | Price per item (can be negative for discount) |
| quantity | Integer | Yes | Number of items |
| name | String(50) | Yes | Item name |
| brand | String(50) | No | Item brand |
| category | String(50) | No | Item category |
| merchant_name | String(50) | No | Merchant name |
| url | String(255) | No | Item URL |

## Notes
- `price` can be negative (e.g., discount line item)
- Total of all (price * quantity) MUST equal `transaction_details.gross_amount`
- Required for some payment methods like Kredivo
""",

    "seller_details": """
# Seller Details Object

Optional. Used in marketplace/sub-merchant scenarios.

```json
{
  "seller_details": {
    "id": "SELLER-001",
    "name": "Toko Rani",
    "email": "toko.rani@example.com",
    "phone": "081223323423",
    "url": "https://tokorani.com",
    "address": {
      "first_name": "Rani",
      "last_name": "Seller",
      "phone": "081223323423",
      "address": "Jl. Sudirman No. 1",
      "city": "Jakarta",
      "postal_code": "10120",
      "country_code": "IDN"
    }
  }
}
```
""",

    "custom_expiry": """
# Custom Expiry Object

Set custom expiry time for pending transactions.

```json
{
  "custom_expiry": {
    "order_time": "2024-01-01 12:00:00 +0700",
    "expiry_duration": 60,
    "unit": "minute"
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| order_time | String | No | Transaction time (format: yyyy-MM-dd HH:mm:ss Z). Defaults to current time. |
| expiry_duration | Integer | Yes | Duration before expiry |
| unit | String | Yes | Time unit: `second`, `minute`, `hour`, `day` |

## Max Expiry by Payment Method
- QRIS (ShopeePay/AirPay acquirer): 5 days
- GoPay: 7 days
- Bank Transfer: varies by bank
""",

    "credit_card_object": """
# Credit Card Object

Used in credit card charge requests.

```json
{
  "credit_card": {
    "token_id": "<token from Get Token API>",
    "authentication": true,
    "bank": "bni",
    "type": "authorize",
    "save_token_id": true,
    "bins": ["48111111", "5211111"],
    "installment": {
      "required": true,
      "terms": {
        "bni": [3, 6, 12],
        "mandiri": [3, 6, 12],
        "bca": [3, 6, 12]
      }
    },
    "channel": "dragon"
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| token_id | String | Yes | Card token from tokenization |
| authentication | Boolean | Recommended | Enable 3D Secure |
| bank | String | No | Acquiring bank name |
| type | String | No | `authorize` for pre-auth |
| save_token_id | Boolean | No | Save token for recurring |
| bins | Array[String] | No | Allowed BIN prefixes |
| installment | Object | No | Installment config |
| channel | String | No | Routing channel |
""",

    "gopay_object": """
# GoPay Object

```json
{
  "gopay": {
    "enable_callback": true,
    "callback_url": "https://yourapp.com/gopay-finish",
    "account_id": "<linked_account_id>",
    "payment_option_token": "<payment_option_token>"
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| enable_callback | Boolean | No | Enable redirect callback |
| callback_url | String | No | URL for post-payment redirect |
| account_id | String | No | For GoPay tokenization |
| payment_option_token | String | No | For GoPay tokenization |
""",

    "shopeepay_object": """
# ShopeePay Object

```json
{
  "shopeepay": {
    "callback_url": "https://yourapp.com/shopeepay-finish"
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| callback_url | String | No | Redirect URL after payment |
""",

    "bank_transfer_object": """
# Bank Transfer (Virtual Account) Object

```json
{
  "bank_transfer": {
    "bank": "bca",
    "va_number": "12345678901",
    "free_text": {
      "inquiry": [{"en": "Payment", "id": "Pembayaran"}],
      "payment": [{"en": "Thank you", "id": "Terima kasih"}]
    },
    "bca": {
      "sub_company_code": "00000"
    }
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| bank | String | Yes | Bank name: bca, bni, bri, permata, cimb |
| va_number | String | No | Custom VA number (auto-generated if empty) |
| free_text | Object | No | Custom text on ATM (BCA only) |
| bca | Object | No | BCA-specific settings |
""",

    "echannel_object": """
# E-Channel (Mandiri Bill Payment) Object

```json
{
  "echannel": {
    "bill_info1": "Payment:",
    "bill_info2": "Online Purchase",
    "bill_info3": "Order:",
    "bill_info4": "ORDER-101",
    "bill_info5": "Amount:",
    "bill_info6": "100000",
    "bill_info7": "Note:",
    "bill_info8": "Thank you"
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| bill_info1 | String(10) | Yes | Bill info label 1 |
| bill_info2 | String(30) | Yes | Bill info value 1 |
| bill_info3–bill_info8 | String | No | Additional bill info pairs |
""",

    "qris_object": """
# QRIS Object

```json
{
  "qris": {
    "acquirer": "gopay"
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| acquirer | String | No | QRIS acquirer: `gopay` (default), `airpay` |
""",

    "ovo_object": """
# OVO Object

OVO payment requires phone number in customer_details. No additional OVO-specific object needed.

```json
{
  "payment_type": "ovo",
  "customer_details": {
    "phone": "08123456789"
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| customer_details.phone | String | Yes | Customer OVO phone number |
""",

    "convenience_store_object": """
# Convenience Store (Over the Counter) Object

```json
{
  "cstore": {
    "store": "indomaret",
    "message": "Payment for Order 101",
    "alfamart_free_text_1": "",
    "alfamart_free_text_2": "",
    "alfamart_free_text_3": ""
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| store | String | Yes | `indomaret` or `alfamart` |
| message | String | No | Message text (Indomaret) |
| alfamart_free_text_1 | String(40) | No | Free text 1 (Alfamart) |
| alfamart_free_text_2 | String(40) | No | Free text 2 (Alfamart) |
| alfamart_free_text_3 | String(40) | No | Free text 3 (Alfamart) |
""",

    "action_object": """
# Action Object

Returned in charge response. Contains URLs for next steps.

```json
{
  "actions": [
    {
      "name": "generate-qr-code",
      "method": "GET",
      "url": "https://api.sandbox.midtrans.com/v2/gopay/xxx/qr-code"
    },
    {
      "name": "deeplink-redirect",
      "method": "GET", 
      "url": "gojek://gopay/merchanttransfer?tref=xxx"
    },
    {
      "name": "get-status",
      "method": "GET",
      "url": "https://api.sandbox.midtrans.com/v2/xxx/status"
    },
    {
      "name": "cancel",
      "method": "POST",
      "url": "https://api.sandbox.midtrans.com/v2/xxx/cancel"
    }
  ]
}
```

| Action Name | Method | Description |
|-------------|--------|-------------|
| generate-qr-code | GET | URL to get QR code image |
| deeplink-redirect | GET | Deep link to open payment app |
| get-status | GET | URL to check transaction status |
| cancel | POST | URL to cancel transaction |
"""
}

# =============================================================================
# SUBSCRIPTION API
# =============================================================================

SUBSCRIPTION_GUIDE = """
# Midtrans Subscription API Guide

## Overview
Subscription API enables recurring payments. Supports Credit Card and GoPay.

## Base URL
- Sandbox: `https://api.sandbox.midtrans.com`
- Production: `https://api.midtrans.com`

## Create Subscription
```
POST /v1/subscriptions
```

### Credit Card Subscription
```json
{
  "name": "Monthly Premium",
  "amount": "100000",
  "currency": "IDR",
  "payment_type": "credit_card",
  "token": "<saved_token_id>",
  "schedule": {
    "interval": 1,
    "interval_unit": "month",
    "max_interval": 12,
    "start_time": "2024-02-01 07:00:00 +0700"
  },
  "retry_schedule": {
    "interval": 1,
    "interval_unit": "day",
    "max_interval": 3
  },
  "metadata": {
    "plan": "premium"
  },
  "customer_details": {
    "first_name": "Budi",
    "last_name": "Utomo",
    "email": "budi@example.com",
    "phone": "081223323423"
  }
}
```

### GoPay Subscription
```json
{
  "name": "Monthly Premium",
  "amount": "100000",
  "currency": "IDR",
  "payment_type": "gopay",
  "gopay": {
    "account_id": "<linked_account_id>"
  },
  "schedule": {
    "interval": 1,
    "interval_unit": "month",
    "max_interval": 12,
    "start_time": "2024-02-01 07:00:00 +0700"
  },
  "customer_details": {
    "first_name": "Budi",
    "email": "budi@example.com",
    "phone": "081223323423"
  }
}
```

### Response
```json
{
  "id": "subscription-id-xxx",
  "name": "Monthly Premium",
  "amount": "100000",
  "currency": "IDR",
  "status": "active",
  "created_at": "2024-01-01 12:00:00",
  "token": "<saved_token_id>",
  "payment_type": "credit_card",
  "schedule": {
    "interval": 1,
    "interval_unit": "month",
    "current_interval": 0,
    "max_interval": 12,
    "start_time": "2024-02-01 07:00:00",
    "next_execution_at": "2024-02-01 07:00:00"
  },
  "retry_schedule": {
    "interval": 1,
    "interval_unit": "day",
    "current_interval": 0,
    "max_interval": 3
  },
  "customer_details": {
    "first_name": "Budi",
    "email": "budi@example.com",
    "phone": "081223323423"
  }
}
```

## Schedule Object

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| interval | Integer | Yes | Charge interval |
| interval_unit | String | Yes | `day`, `week`, `month` |
| max_interval | Integer | No | Max number of charges |
| start_time | String | No | First charge time (ISO format + timezone) |

## Retry Schedule Object

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| interval | Integer | Yes | Retry interval |
| interval_unit | String | Yes | `day`, `hour`, `minute` |
| max_interval | Integer | Yes | Max retry attempts |

## Get Subscription
```
GET /v1/subscriptions/{subscription_id}
```

## Disable Subscription
```
POST /v1/subscriptions/{subscription_id}/disable
```
Temporarily pause. Can be re-enabled.

## Enable Subscription
```
POST /v1/subscriptions/{subscription_id}/enable
```
Resume a disabled subscription.

## Cancel Subscription
```
POST /v1/subscriptions/{subscription_id}/cancel
```
Permanently cancel. Cannot be re-enabled.

## Update Subscription
```
PATCH /v1/subscriptions/{subscription_id}
```

```json
{
  "name": "Updated Plan",
  "amount": "150000",
  "schedule": {
    "interval": 1,
    "interval_unit": "month"
  }
}
```

## Subscription Status Values
- `active`: Subscription is running
- `inactive`: Disabled, can be re-enabled
- `cancelled`: Permanently cancelled

## HTTP Notifications
Each subscription charge creates a transaction that sends notifications:
- Same as regular transaction notifications
- Contains subscription_id in the payload
- Handle the same way as regular payment notifications
"""

# =============================================================================
# NOTIFICATION HANDLING
# =============================================================================

NOTIFICATION_GUIDE = """
# Midtrans Notification Handling Guide

## Overview
Midtrans sends HTTP POST notifications (webhooks) to your server when a transaction
status changes. This is the MOST RELIABLE way to know payment status.

## Setup
1. Go to Midtrans Dashboard > Settings > Configuration
2. Set "Payment Notification URL" to your endpoint
3. Endpoint must be publicly accessible (HTTPS recommended)

## Notification payload (POST JSON)
```json
{
  "transaction_time": "2024-01-01 12:00:00",
  "transaction_status": "settlement",
  "transaction_id": "xxxx-xxxx-xxxx",
  "status_message": "midtrans payment notification",
  "status_code": "200",
  "signature_key": "sha512hash...",
  "settlement_time": "2024-01-01 12:05:00",
  "payment_type": "bank_transfer",
  "order_id": "ORDER-101",
  "merchant_id": "M012345",
  "gross_amount": "100000.00",
  "fraud_status": "accept",
  "currency": "IDR"
}
```

## Signature Verification (CRITICAL)
Always verify the signature_key before trusting a notification:

```
signature_key = SHA512(order_id + status_code + gross_amount + server_key)
```

### Python Example
```python
import hashlib

def verify_signature(notification, server_key):
    order_id = notification["order_id"]
    status_code = notification["status_code"]
    gross_amount = notification["gross_amount"]
    received_signature = notification["signature_key"]

    raw = f"{order_id}{status_code}{gross_amount}{server_key}"
    calculated = hashlib.sha512(raw.encode()).hexdigest()
    
    return calculated == received_signature
```

### Node.js Example
```javascript
const crypto = require('crypto');

function verifySignature(notification, serverKey) {
    const { order_id, status_code, gross_amount, signature_key } = notification;
    const raw = order_id + status_code + gross_amount + serverKey;
    const calculated = crypto.createHash('sha512').update(raw).digest('hex');
    return calculated === signature_key;
}
```

## Transaction Status Values

| Status | Description |
|--------|-------------|
| capture | Card payment captured (check fraud_status) |
| settlement | Payment complete and settled |
| pending | Waiting for customer payment |
| deny | Payment denied (card/fraud) |
| cancel | Cancelled by merchant or Midtrans |
| expire | Payment window expired |
| refund | Refunded to customer |
| partial_refund | Partially refunded |
| authorize | Pre-authorized (card only) |
| failure | Payment failed |

## Fraud Status Values (Credit Card)

| Status | Description |
|--------|-------------|
| accept | Transaction accepted |
| challenge | Review needed (accept/deny in dashboard) |
| deny | Rejected by fraud detection |

## Best Practices

### 1. Always Verify Signature
Never trust a notification without verifying the signature_key.

### 2. Handle Idempotently
You may receive the same notification multiple times. Use order_id + transaction_status
as the idempotency key.

### 3. Return HTTP 200 Quickly
Return 200 response as fast as possible. Do heavy processing asynchronously.
If you don't return 200, Midtrans will retry with exponential backoff.

### 4. Don't Rely Only on Frontend Callbacks
Frontend callbacks (Snap.js onSuccess/onPending/onError) can be manipulated.
Always verify server-to-server via notification.

### 5. Recommended Logic
```python
def handle_notification(data):
    if not verify_signature(data, SERVER_KEY):
        return error(403, "Invalid signature")
    
    order_id = data["order_id"]
    status = data["transaction_status"]
    fraud = data.get("fraud_status")
    payment_type = data["payment_type"]
    
    if status == "capture":
        if payment_type == "credit_card":
            if fraud == "accept":
                set_order_status(order_id, "paid")
            elif fraud == "challenge":
                set_order_status(order_id, "review")
            elif fraud == "deny":
                set_order_status(order_id, "denied")
    elif status == "settlement":
        set_order_status(order_id, "paid")
    elif status == "pending":
        set_order_status(order_id, "pending")
    elif status in ("deny", "cancel", "expire"):
        set_order_status(order_id, "failed")
    elif status == "refund":
        set_order_status(order_id, "refunded")
    
    return ok(200)
```

### 6. Retry Mechanism
Midtrans retries failed notifications (non-200 response):
- Multiple retries with exponential backoff
- Ensure your endpoint is idempotent

## Override Notification URL
You can set per-transaction notification URLs in the Charge request headers:
```
X-Override-Notification: https://yourserver.com/alt-notification
X-Append-Notification: https://yourserver.com/extra-notification
```

- **Override**: Replaces the default notification URL
- **Append**: Adds additional URL (max 2 URLs, comma-separated)
"""

# =============================================================================
# TRANSACTION MANAGEMENT
# =============================================================================

TRANSACTION_MANAGEMENT_GUIDE = """
# Transaction Management API

## Get Transaction Status
```
GET /v2/{order_id}/status
```

### Response
```json
{
  "status_code": "200",
  "status_message": "Success, transaction is found",
  "transaction_id": "xxxx-xxxx-xxxx",
  "order_id": "ORDER-101",
  "gross_amount": "100000.00",
  "payment_type": "bank_transfer",
  "transaction_time": "2024-01-01 12:00:00",
  "transaction_status": "settlement",
  "fraud_status": "accept",
  "settlement_time": "2024-01-01 12:05:00",
  "va_numbers": [
    {"bank": "bca", "va_number": "12345678901"}
  ]
}
```

## Cancel Transaction
```
POST /v2/{order_id}/cancel
```
- Cancels a transaction
- Only for `pending` or `challenge` status
- For credit card: can cancel `capture` status within same day

## Expire Transaction
```
POST /v2/{order_id}/expire
```
- Forces a pending transaction to expire
- Only for `pending` status
- After expiry, customer cannot complete payment

## Refund Transaction (Async)
```
POST /v2/{order_id}/refund
```

### Request Body
```json
{
  "refund_key": "unique-refund-key-001",
  "amount": 50000,
  "reason": "Customer request"
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| refund_key | String | Yes | Unique ID for this refund |
| amount | Integer | No | Partial amount (full refund if omitted) |
| reason | String | No | Refund reason |

### Notes
- `refund_key` prevents duplicate refunds
- Partial refund supported (multiple refunds until full amount)
- Async: refund is processed but may not be instant

## Direct Refund (Sync)
```
POST /v2/{order_id}/refund/online/direct
```

### Request Body
```json
{
  "refund_key": "unique-refund-key-001",
  "amount": 50000,
  "reason": "Customer request"
}
```

### Notes
- Same as refund but processes synchronously
- Response immediately confirms refund status
- Not all payment methods support direct refund

## Capture Transaction (Credit Card Pre-auth)
```
POST /v2/capture
```

### Request Body
```json
{
  "transaction_id": "xxxx-xxxx-xxxx",
  "gross_amount": 100000
}
```

- Only for credit card with `type: "authorize"`
- Captures the pre-authorized amount
- Can capture partial amount

## Get Transaction Status B2B
```
GET /v2/{order_id}/status/b2b
```
- Returns additional B2B-specific fields
- Includes more detailed status information
"""

# =============================================================================
# STATUS CODES
# =============================================================================

STATUS_CODES = {
    "2xx": """
# Midtrans Status Code 2xx (Success)

| Code | Description |
|------|-------------|
| 200 | Success/OK. Transaction is found/successful |
| 201 | Created. Transaction is successfully created (pending payment) |
| 202 | Accepted. Request accepted, waiting to be processed |

## Common Scenarios
- **200**: Get Status returns found transaction, settlement complete
- **201**: Charge creates a new pending transaction
- **202**: Idempotent retry while first request still processing
""",

    "3xx": """
# Midtrans Status Code 3xx (Redirection/Pending)

| Code | Description |
|------|-------------|
| 300 | Transaction is denied by the bank (moved temporarily) |

## Note
300 series codes are rarely used directly. Most transaction status 
changes are communicated via the `transaction_status` field.
""",

    "4xx": """
# Midtrans Status Code 4xx (Client Error)

| Code | Description |
|------|-------------|
| 400 | Bad Request. Validation error, missing required field, or invalid value |
| 401 | Unauthorized. Invalid or missing authorization header/server key |
| 402 | Payment Required. Transaction denied by payment provider |
| 403 | Forbidden. Access denied, IP not whitelisted, or feature not enabled |
| 404 | Not Found. Transaction with given order_id not found |
| 405 | Method Not Allowed. Wrong HTTP method |
| 406 | Not Acceptable. Duplicate order_id, transaction already exists |
| 407 | Expired. Transaction has expired |
| 408 | Request Timeout |
| 409 | Conflict. Transaction cannot transition to requested state |
| 410 | Gone. Transaction no longer available |
| 411 | Length Required |
| 413 | Request Entity Too Large (max 16KB) |
| 429 | Too Many Requests. Rate limit exceeded |

## Common Issues & Solutions
- **400**: Check JSON format, required fields, field types
- **401**: Verify Server Key is correct, Base64 encoding includes ":"
- **404**: Check order_id is correct and transaction was created
- **406**: Use unique order_id for each new transaction
- **409**: Transaction status doesn't allow this action
- **429**: Implement exponential backoff retry, reduce request frequency
""",

    "5xx": """
# Midtrans Status Code 5xx (Server Error)

| Code | Description |
|------|-------------|
| 500 | Internal Server Error. Midtrans server issue |
| 501 | Not Implemented. Feature/payment method not available |
| 502 | Bad Gateway |
| 503 | Service Unavailable. Temporary server maintenance |
| 504 | Gateway Timeout |

## Handling 5xx Errors
- Implement retry with exponential backoff
- Use Idempotency-Key header for safe retries
- Check Midtrans status page if persistent
- Contact Midtrans support if recurring
"""
}

# =============================================================================
# TESTING CREDENTIALS
# =============================================================================

TESTING_CREDENTIALS = """
# Midtrans Sandbox Testing Credentials

## Credit Card Test Numbers

### Success Scenarios
| Card Number | 3DS | Description |
|-------------|-----|-------------|
| 4811 1111 1111 1114 | Yes | Visa - Success, no challenge |
| 5211 1111 1111 1117 | Yes | Mastercard - Success |
| 4511 1111 1111 1110 | Yes | Visa - Success (Full PAN) |

### Failure Scenarios
| Card Number | 3DS | Description |
|-------------|-----|-------------|
| 4911 1111 1111 1113 | Yes | Challenge by FDS |
| 4511 1111 1111 1117 | Yes | Denied by FDS |
| 4411 1111 1111 1118 | Yes | Expire |

### Test Values
- **CVV**: Any 3 digits (e.g., 123)
- **Exp Month**: Any future month (01-12)
- **Exp Year**: Any future year
- **3DS Password**: Usually automatic in sandbox

## Bank Transfer (VA)
- Payment simulation via Midtrans Dashboard > Simulator
- Or use Midtrans sandbox simulator endpoints

## GoPay
- Sandbox automatically simulates GoPay payment
- Use simulator in Midtrans Dashboard

## ShopeePay
- Sandbox redirects to test payment page
- Click "Proceed" to simulate payment

## Over the Counter (Indomaret/Alfamart)
- Use payment_code from response
- Simulate payment via Dashboard > Simulator

## General Notes
- Sandbox transactions are NOT real
- Use Sandbox Server Key (prefix: SB-Mid-server-...)
- Use Sandbox Client Key (prefix: SB-Mid-client-...)
- Dashboard: https://dashboard.sandbox.midtrans.com

## Going Live Checklist
1. Get Production Server Key and Client Key
2. Change base URL from sandbox to production
3. Update notification URL for production
4. Test with small real transactions
5. Enable HTTPS on your notification endpoint
6. Whitelist Midtrans IP addresses (if applicable)
"""

# =============================================================================
# IMPLEMENTATION EXAMPLES
# =============================================================================

IMPLEMENTATION_EXAMPLES = {
    "python": """
# Python (Flask/FastAPI) Midtrans Integration

## Installation
```bash
pip install midtransclient
# or manually:
pip install requests
```

## Using midtransclient library

### Snap Integration
```python
import midtransclient

# Create Snap API instance
snap = midtransclient.Snap(
    is_production=False,
    server_key='SB-Mid-server-xxxx',
    client_key='SB-Mid-client-xxxx'
)

# Create transaction
param = {
    "transaction_details": {
        "order_id": "ORDER-101",
        "gross_amount": 100000
    },
    "customer_details": {
        "first_name": "Budi",
        "email": "budi@example.com",
        "phone": "081223323423"
    },
    "item_details": [{
        "id": "ITEM1",
        "price": 100000,
        "quantity": 1,
        "name": "Product"
    }]
}

transaction = snap.create_transaction(param)
token = transaction['token']
redirect_url = transaction['redirect_url']
```

### Core API Integration
```python
import midtransclient

core_api = midtransclient.CoreApi(
    is_production=False,
    server_key='SB-Mid-server-xxxx',
    client_key='SB-Mid-client-xxxx'
)

# Charge GoPay
param = {
    "payment_type": "gopay",
    "transaction_details": {
        "order_id": "ORDER-101",
        "gross_amount": 100000
    }
}

charge_response = core_api.charge(param)
print(charge_response)
```

### Notification Handler (Flask)
```python
from flask import Flask, request, jsonify
import midtransclient

app = Flask(__name__)

api_client = midtransclient.CoreApi(
    is_production=False,
    server_key='SB-Mid-server-xxxx'
)

@app.route("/notification", methods=["POST"])
def notification():
    notification_data = request.json
    
    # Get transaction status from Midtrans (recommended)
    status_response = api_client.transactions.status(
        notification_data['transaction_id']
    )
    
    order_id = status_response['order_id']
    transaction_status = status_response['transaction_status']
    fraud_status = status_response.get('fraud_status', '')
    payment_type = status_response['payment_type']
    
    if transaction_status == 'capture':
        if fraud_status == 'accept':
            update_order(order_id, 'paid')
    elif transaction_status == 'settlement':
        update_order(order_id, 'paid')
    elif transaction_status in ('cancel', 'deny', 'expire'):
        update_order(order_id, 'failed')
    elif transaction_status == 'pending':
        update_order(order_id, 'pending')
    elif transaction_status == 'refund':
        update_order(order_id, 'refunded')
    
    return jsonify({"status": "ok"})
```

### Manual Integration (without library)
```python
import base64
import hashlib
import requests
from typing import Optional

class MidtransClient:
    def __init__(self, server_key: str, is_production: bool = False):
        self.server_key = server_key
        self.base_url = (
            "https://api.midtrans.com" if is_production
            else "https://api.sandbox.midtrans.com"
        )
        self.snap_url = (
            "https://app.midtrans.com" if is_production
            else "https://app.sandbox.midtrans.com"
        )
        auth = base64.b64encode(f"{server_key}:".encode()).decode()
        self.headers = {
            "Authorization": f"Basic {auth}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
    
    def create_snap_transaction(self, params: dict) -> dict:
        url = f"{self.snap_url}/snap/v1/transactions"
        response = requests.post(url, json=params, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def charge(self, params: dict) -> dict:
        url = f"{self.base_url}/v2/charge"
        response = requests.post(url, json=params, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def get_status(self, order_id: str) -> dict:
        url = f"{self.base_url}/v2/{order_id}/status"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def cancel(self, order_id: str) -> dict:
        url = f"{self.base_url}/v2/{order_id}/cancel"
        response = requests.post(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def expire(self, order_id: str) -> dict:
        url = f"{self.base_url}/v2/{order_id}/expire"
        response = requests.post(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def refund(self, order_id: str, refund_key: str,
               amount: Optional[int] = None,
               reason: Optional[str] = None) -> dict:
        url = f"{self.base_url}/v2/{order_id}/refund"
        body = {"refund_key": refund_key}
        if amount:
            body["amount"] = amount
        if reason:
            body["reason"] = reason
        response = requests.post(url, json=body, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    @staticmethod
    def verify_signature(order_id: str, status_code: str,
                         gross_amount: str, server_key: str,
                         signature: str) -> bool:
        raw = f"{order_id}{status_code}{gross_amount}{server_key}"
        calculated = hashlib.sha512(raw.encode()).hexdigest()
        return calculated == signature
```

### FastAPI Integration
```python
from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel
import midtransclient

app = FastAPI()

snap = midtransclient.Snap(
    is_production=False,
    server_key='SB-Mid-server-xxxx',
    client_key='SB-Mid-client-xxxx'
)

class TransactionRequest(BaseModel):
    order_id: str
    amount: int
    first_name: str
    email: str
    phone: str

@app.post("/create-transaction")
async def create_transaction(req: TransactionRequest):
    param = {
        "transaction_details": {
            "order_id": req.order_id,
            "gross_amount": req.amount
        },
        "customer_details": {
            "first_name": req.first_name,
            "email": req.email,
            "phone": req.phone
        }
    }
    transaction = snap.create_transaction(param)
    return transaction

@app.post("/notification")
async def handle_notification(request: Request):
    data = await request.json()
    # Verify and process (see notification guide)
    return {"status": "ok"}
```
""",

    "django": """
# Django Midtrans Integration

## Installation
```bash
pip install midtransclient django djangorestframework
```

## Project Setup

### settings.py
```python
# Add to your Django settings.py

MIDTRANS_SERVER_KEY = os.environ.get("MIDTRANS_SERVER_KEY", "SB-Mid-server-xxxx")
MIDTRANS_CLIENT_KEY = os.environ.get("MIDTRANS_CLIENT_KEY", "SB-Mid-client-xxxx")
MIDTRANS_IS_PRODUCTION = os.environ.get("MIDTRANS_IS_PRODUCTION", "False") == "True"
MIDTRANS_MERCHANT_ID = os.environ.get("MIDTRANS_MERCHANT_ID", "")

# Base URLs
MIDTRANS_API_URL = (
    "https://api.midtrans.com" if MIDTRANS_IS_PRODUCTION
    else "https://api.sandbox.midtrans.com"
)
MIDTRANS_SNAP_URL = (
    "https://app.midtrans.com" if MIDTRANS_IS_PRODUCTION
    else "https://app.sandbox.midtrans.com"
)
```

### models.py
```python
from django.db import models

class Order(models.Model):
    class PaymentStatus(models.TextChoices):
        PENDING = "pending", "Pending"
        PAID = "paid", "Paid"
        FAILED = "failed", "Failed"
        EXPIRED = "expired", "Expired"
        REFUNDED = "refunded", "Refunded"
        CHALLENGE = "challenge", "Challenge"

    order_id = models.CharField(max_length=100, unique=True, db_index=True)
    gross_amount = models.IntegerField()
    payment_type = models.CharField(max_length=50, blank=True, default="")
    payment_status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING,
    )
    snap_token = models.CharField(max_length=255, blank=True, default="")
    snap_redirect_url = models.URLField(blank=True, default="")
    midtrans_transaction_id = models.CharField(max_length=100, blank=True, default="")
    customer_first_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    customer_phone = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.order_id} - {self.payment_status}"
```

### midtrans_service.py (Service Layer)
```python
import hashlib
import logging
import midtransclient
from django.conf import settings

logger = logging.getLogger(__name__)

def get_snap_client():
    return midtransclient.Snap(
        is_production=settings.MIDTRANS_IS_PRODUCTION,
        server_key=settings.MIDTRANS_SERVER_KEY,
        client_key=settings.MIDTRANS_CLIENT_KEY,
    )

def get_core_api_client():
    return midtransclient.CoreApi(
        is_production=settings.MIDTRANS_IS_PRODUCTION,
        server_key=settings.MIDTRANS_SERVER_KEY,
        client_key=settings.MIDTRANS_CLIENT_KEY,
    )

def create_snap_transaction(order):
    \"\"\"Create a Snap transaction and return token + redirect URL.\"\"\"
    snap = get_snap_client()
    param = {
        "transaction_details": {
            "order_id": order.order_id,
            "gross_amount": order.gross_amount,
        },
        "customer_details": {
            "first_name": order.customer_first_name,
            "email": order.customer_email,
            "phone": order.customer_phone,
        },
    }
    transaction = snap.create_transaction(param)
    order.snap_token = transaction["token"]
    order.snap_redirect_url = transaction["redirect_url"]
    order.save(update_fields=["snap_token", "snap_redirect_url"])
    return transaction

def charge_core_api(payment_type, order, payment_params=None):
    \"\"\"Charge via Core API with a specific payment type.\"\"\"
    core = get_core_api_client()
    param = {
        "payment_type": payment_type,
        "transaction_details": {
            "order_id": order.order_id,
            "gross_amount": order.gross_amount,
        },
        "customer_details": {
            "first_name": order.customer_first_name,
            "email": order.customer_email,
            "phone": order.customer_phone,
        },
    }
    if payment_params:
        param.update(payment_params)
    return core.charge(param)

def get_transaction_status(order_id):
    \"\"\"Get current transaction status from Midtrans.\"\"\"
    core = get_core_api_client()
    return core.transactions.status(order_id)

def verify_notification_signature(notification):
    \"\"\"Verify Midtrans webhook notification signature.\"\"\"
    order_id = notification.get("order_id", "")
    status_code = notification.get("status_code", "")
    gross_amount = notification.get("gross_amount", "")
    signature_key = notification.get("signature_key", "")
    raw = f"{order_id}{status_code}{gross_amount}{settings.MIDTRANS_SERVER_KEY}"
    expected = hashlib.sha512(raw.encode()).hexdigest()
    return expected == signature_key
```

### views.py (Django Views - Function Based)
```python
import json
import logging
import uuid
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST, require_GET
from .models import Order
from .midtrans_service import (
    create_snap_transaction,
    charge_core_api,
    get_transaction_status,
    verify_notification_signature,
)

logger = logging.getLogger(__name__)

@require_POST
def create_transaction(request):
    \"\"\"Create a Snap transaction.\"\"\"
    data = json.loads(request.body)
    order = Order.objects.create(
        order_id=f"ORDER-{uuid.uuid4().hex[:8].upper()}",
        gross_amount=data["amount"],
        customer_first_name=data["first_name"],
        customer_email=data["email"],
        customer_phone=data["phone"],
    )
    result = create_snap_transaction(order)
    return JsonResponse({
        "order_id": order.order_id,
        "token": result["token"],
        "redirect_url": result["redirect_url"],
    })

@require_POST
def charge_gopay(request):
    \"\"\"Charge using GoPay via Core API.\"\"\"
    data = json.loads(request.body)
    order = Order.objects.create(
        order_id=f"ORDER-{uuid.uuid4().hex[:8].upper()}",
        gross_amount=data["amount"],
        customer_first_name=data["first_name"],
        customer_email=data["email"],
        customer_phone=data["phone"],
    )
    result = charge_core_api("gopay", order, {
        "gopay": {
            "enable_callback": True,
            "callback_url": data.get("callback_url", "https://yourapp.com/finish"),
        }
    })
    return JsonResponse(result)

@require_POST
def charge_bank_transfer(request):
    \"\"\"Charge using Bank Transfer VA via Core API.\"\"\"
    data = json.loads(request.body)
    bank = data.get("bank", "bca")  # bca, bni, bri, permata, cimb
    order = Order.objects.create(
        order_id=f"ORDER-{uuid.uuid4().hex[:8].upper()}",
        gross_amount=data["amount"],
        customer_first_name=data["first_name"],
        customer_email=data["email"],
        customer_phone=data["phone"],
    )
    result = charge_core_api("bank_transfer", order, {
        "bank_transfer": {"bank": bank}
    })
    return JsonResponse(result)

@csrf_exempt
@require_POST
def notification_handler(request):
    \"\"\"Handle Midtrans webhook notification.\"\"\"
    try:
        notification = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    # CRITICAL: Verify signature
    if not verify_notification_signature(notification):
        logger.warning("Invalid signature for order %s", notification.get("order_id"))
        return JsonResponse({"error": "Invalid signature"}, status=403)

    order_id = notification["order_id"]
    transaction_status = notification["transaction_status"]
    fraud_status = notification.get("fraud_status", "")
    payment_type = notification.get("payment_type", "")

    try:
        order = Order.objects.get(order_id=order_id)
    except Order.DoesNotExist:
        logger.error("Order not found: %s", order_id)
        return JsonResponse({"error": "Order not found"}, status=404)

    # Update payment type and transaction id
    order.payment_type = payment_type
    order.midtrans_transaction_id = notification.get("transaction_id", "")

    # Map transaction status
    if transaction_status == "capture":
        if payment_type == "credit_card":
            if fraud_status == "accept":
                order.payment_status = Order.PaymentStatus.PAID
            elif fraud_status == "challenge":
                order.payment_status = Order.PaymentStatus.CHALLENGE
            else:
                order.payment_status = Order.PaymentStatus.FAILED
    elif transaction_status == "settlement":
        order.payment_status = Order.PaymentStatus.PAID
    elif transaction_status == "pending":
        order.payment_status = Order.PaymentStatus.PENDING
    elif transaction_status in ("cancel", "deny", "expire"):
        order.payment_status = Order.PaymentStatus.FAILED
    elif transaction_status == "refund":
        order.payment_status = Order.PaymentStatus.REFUNDED

    order.save()
    logger.info("Order %s updated to %s", order_id, order.payment_status)
    return JsonResponse({"status": "ok"})

@require_GET
def check_status(request, order_id):
    \"\"\"Check transaction status from Midtrans.\"\"\"
    try:
        order = Order.objects.get(order_id=order_id)
    except Order.DoesNotExist:
        return JsonResponse({"error": "Order not found"}, status=404)
    status = get_transaction_status(order_id)
    return JsonResponse(status)
```

### urls.py
```python
from django.urls import path
from . import views

urlpatterns = [
    path("create-transaction/", views.create_transaction, name="create_transaction"),
    path("charge/gopay/", views.charge_gopay, name="charge_gopay"),
    path("charge/bank-transfer/", views.charge_bank_transfer, name="charge_bank_transfer"),
    path("notification/", views.notification_handler, name="notification_handler"),
    path("status/<str:order_id>/", views.check_status, name="check_status"),
]
```

### Django REST Framework Serializers + ViewSets
```python
# serializers.py
from rest_framework import serializers
from .models import Order

class CreateTransactionSerializer(serializers.Serializer):
    amount = serializers.IntegerField(min_value=1)
    first_name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=20)

class ChargeGopaySerializer(serializers.Serializer):
    amount = serializers.IntegerField(min_value=1)
    first_name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=20)
    callback_url = serializers.URLField(required=False, default="https://yourapp.com/finish")

class ChargeBankTransferSerializer(serializers.Serializer):
    amount = serializers.IntegerField(min_value=1)
    first_name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=20)
    bank = serializers.ChoiceField(choices=["bca", "bni", "bri", "permata", "cimb"], default="bca")

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = "__all__"

# views_api.py (DRF ViewSets)
import uuid
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Order
from .serializers import (
    CreateTransactionSerializer,
    ChargeGopaySerializer,
    ChargeBankTransferSerializer,
    OrderSerializer,
)
from .midtrans_service import (
    create_snap_transaction,
    charge_core_api,
    get_transaction_status,
    verify_notification_signature,
)

@api_view(["POST"])
def create_transaction(request):
    serializer = CreateTransactionSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    d = serializer.validated_data
    order = Order.objects.create(
        order_id=f"ORDER-{uuid.uuid4().hex[:8].upper()}",
        gross_amount=d["amount"],
        customer_first_name=d["first_name"],
        customer_email=d["email"],
        customer_phone=d["phone"],
    )
    result = create_snap_transaction(order)
    return Response({
        "order_id": order.order_id,
        "token": result["token"],
        "redirect_url": result["redirect_url"],
    })

@api_view(["POST"])
def charge_gopay(request):
    serializer = ChargeGopaySerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    d = serializer.validated_data
    order = Order.objects.create(
        order_id=f"ORDER-{uuid.uuid4().hex[:8].upper()}",
        gross_amount=d["amount"],
        customer_first_name=d["first_name"],
        customer_email=d["email"],
        customer_phone=d["phone"],
    )
    result = charge_core_api("gopay", order, {
        "gopay": {"enable_callback": True, "callback_url": d["callback_url"]}
    })
    return Response(result)

@api_view(["POST"])
@permission_classes([AllowAny])
def notification_handler(request):
    notification = request.data
    if not verify_notification_signature(notification):
        return Response({"error": "Invalid signature"}, status=status.HTTP_403_FORBIDDEN)
    order_id = notification["order_id"]
    try:
        order = Order.objects.get(order_id=order_id)
    except Order.DoesNotExist:
        return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)

    transaction_status = notification["transaction_status"]
    fraud_status = notification.get("fraud_status", "")
    payment_type = notification.get("payment_type", "")
    order.payment_type = payment_type
    order.midtrans_transaction_id = notification.get("transaction_id", "")

    if transaction_status == "capture":
        if fraud_status == "accept":
            order.payment_status = Order.PaymentStatus.PAID
        elif fraud_status == "challenge":
            order.payment_status = Order.PaymentStatus.CHALLENGE
        else:
            order.payment_status = Order.PaymentStatus.FAILED
    elif transaction_status == "settlement":
        order.payment_status = Order.PaymentStatus.PAID
    elif transaction_status == "pending":
        order.payment_status = Order.PaymentStatus.PENDING
    elif transaction_status in ("cancel", "deny", "expire"):
        order.payment_status = Order.PaymentStatus.FAILED
    elif transaction_status == "refund":
        order.payment_status = Order.PaymentStatus.REFUNDED

    order.save()
    return Response({"status": "ok"})

@api_view(["GET"])
def check_status(request, order_id):
    try:
        order = Order.objects.get(order_id=order_id)
    except Order.DoesNotExist:
        return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
    result = get_transaction_status(order_id)
    return Response(result)
```

### Snap Frontend Template (Django)
```html
<!-- templates/payment/checkout.html -->
{% load static %}
<!DOCTYPE html>
<html>
<head>
    <title>Checkout</title>
    {% if is_production %}
    <script src="https://app.midtrans.com/snap/snap.js"
            data-client-key="{{ client_key }}"></script>
    {% else %}
    <script src="https://app.sandbox.midtrans.com/snap/snap.js"
            data-client-key="{{ client_key }}"></script>
    {% endif %}
</head>
<body>
    <h1>Checkout</h1>
    <p>Order: {{ order.order_id }}</p>
    <p>Amount: Rp {{ order.gross_amount|floatformat:0 }}</p>
    <button id="pay-button">Pay Now</button>

    <script>
    document.getElementById('pay-button').addEventListener('click', function () {
        snap.pay('{{ snap_token }}', {
            onSuccess: function(result) {
                window.location.href = '/payment/success/?order_id={{ order.order_id }}';
            },
            onPending: function(result) {
                window.location.href = '/payment/pending/?order_id={{ order.order_id }}';
            },
            onError: function(result) {
                window.location.href = '/payment/error/?order_id={{ order.order_id }}';
            },
            onClose: function() {
                console.log('Payment popup closed');
            }
        });
    });
    </script>
</body>
</html>
```

### Django Management Command (Check Pending Orders)
```python
# management/commands/check_pending_orders.py
from django.core.management.base import BaseCommand
from payments.models import Order
from payments.midtrans_service import get_transaction_status

class Command(BaseCommand):
    help = "Check status of pending orders from Midtrans"

    def handle(self, *args, **options):
        pending_orders = Order.objects.filter(
            payment_status=Order.PaymentStatus.PENDING
        )
        for order in pending_orders:
            try:
                status = get_transaction_status(order.order_id)
                ts = status.get("transaction_status", "")
                if ts == "settlement":
                    order.payment_status = Order.PaymentStatus.PAID
                    order.save()
                    self.stdout.write(f"{order.order_id}: settled")
                elif ts in ("cancel", "deny", "expire"):
                    order.payment_status = Order.PaymentStatus.FAILED
                    order.save()
                    self.stdout.write(f"{order.order_id}: {ts}")
            except Exception as e:
                self.stderr.write(f"{order.order_id}: error - {e}")
```

### .env (Django)
```bash
MIDTRANS_SERVER_KEY=SB-Mid-server-xxxx
MIDTRANS_CLIENT_KEY=SB-Mid-client-xxxx
MIDTRANS_IS_PRODUCTION=False
MIDTRANS_MERCHANT_ID=G000000000
```
""",

    "nodejs": """
# Node.js (Express/NestJS) Midtrans Integration

## Installation
```bash
npm install midtrans-client
```

## Snap Integration
```javascript
const midtransClient = require('midtrans-client');

const snap = new midtransClient.Snap({
  isProduction: false,
  serverKey: 'SB-Mid-server-xxxx',
  clientKey: 'SB-Mid-client-xxxx'
});

// Create transaction
const parameter = {
  transaction_details: {
    order_id: 'ORDER-101',
    gross_amount: 100000
  },
  customer_details: {
    first_name: 'Budi',
    email: 'budi@example.com',
    phone: '081223323423'
  },
  item_details: [{
    id: 'ITEM1',
    price: 100000,
    quantity: 1,
    name: 'Product'
  }]
};

const transaction = await snap.createTransaction(parameter);
console.log(transaction.token);
console.log(transaction.redirect_url);
```

## Core API Integration
```javascript
const core = new midtransClient.CoreApi({
  isProduction: false,
  serverKey: 'SB-Mid-server-xxxx',
  clientKey: 'SB-Mid-client-xxxx'
});

// Charge Bank Transfer
const chargeResponse = await core.charge({
  payment_type: 'bank_transfer',
  transaction_details: {
    order_id: 'ORDER-101',
    gross_amount: 100000
  },
  bank_transfer: {
    bank: 'bca'
  }
});
```

## Express Notification Handler
```javascript
const express = require('express');
const midtransClient = require('midtrans-client');
const crypto = require('crypto');
const app = express();
app.use(express.json());

const serverKey = 'SB-Mid-server-xxxx';
const apiClient = new midtransClient.CoreApi({
  isProduction: false,
  serverKey
});

function verifySignature(notification) {
  const { order_id, status_code, gross_amount, signature_key } = notification;
  const raw = order_id + status_code + gross_amount + serverKey;
  const hash = crypto.createHash('sha512').update(raw).digest('hex');
  return hash === signature_key;
}

app.post('/notification', async (req, res) => {
  const notification = req.body;
  
  if (!verifySignature(notification)) {
    return res.status(403).json({ error: 'Invalid signature' });
  }
  
  // Recommended: verify with Midtrans API
  const statusResponse = await apiClient.transaction.status(
    notification.order_id
  );
  
  const { order_id, transaction_status, fraud_status } = statusResponse;
  
  switch (transaction_status) {
    case 'capture':
      if (fraud_status === 'accept') await setOrderPaid(order_id);
      break;
    case 'settlement':
      await setOrderPaid(order_id);
      break;
    case 'cancel':
    case 'deny':
    case 'expire':
      await setOrderFailed(order_id);
      break;
    case 'pending':
      await setOrderPending(order_id);
      break;
    case 'refund':
      await setOrderRefunded(order_id);
      break;
  }
  
  res.status(200).json({ status: 'ok' });
});

app.listen(3000);
```

## Frontend HTML
```html
<!DOCTYPE html>
<html>
<head>
  <script src="https://app.sandbox.midtrans.com/snap/snap.js"
          data-client-key="SB-Mid-client-xxxx"></script>
</head>
<body>
  <button id="pay-button">Pay Now</button>
  <script>
    document.getElementById('pay-button').addEventListener('click', async () => {
      const response = await fetch('/create-transaction', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          order_id: 'ORDER-' + Date.now(),
          amount: 100000,
          first_name: 'Budi',
          email: 'budi@example.com'
        })
      });
      const { token } = await response.json();
      
      snap.pay(token, {
        onSuccess: (result) => console.log('Success', result),
        onPending: (result) => console.log('Pending', result),
        onError: (result) => console.log('Error', result),
        onClose: () => console.log('Popup closed')
      });
    });
  </script>
</body>
</html>
```
""",

    "go": """
# Go Midtrans Integration

## Installation
```bash
go get github.com/midtrans/midtrans-go
```

## Snap Integration
```go
package main

import (
    "fmt"
    "github.com/midtrans/midtrans-go"
    "github.com/midtrans/midtrans-go/snap"
)

func main() {
    // Setup
    s := snap.Client{}
    s.New("SB-Mid-server-xxxx", midtrans.Sandbox)
    
    // Create transaction
    req := &snap.Request{
        TransactionDetails: midtrans.TransactionDetails{
            OrderID:  "ORDER-101",
            GrossAmt: 100000,
        },
        CustomerDetail: &midtrans.CustomerDetails{
            FName: "Budi",
            Email: "budi@example.com",
            Phone: "081223323423",
        },
    }
    
    snapResp, err := s.CreateTransaction(req)
    if err != nil {
        panic(err)
    }
    fmt.Println("Token:", snapResp.Token)
    fmt.Println("URL:", snapResp.RedirectURL)
}
```

## Core API
```go
package main

import (
    "github.com/midtrans/midtrans-go"
    "github.com/midtrans/midtrans-go/coreapi"
)

func main() {
    c := coreapi.Client{}
    c.New("SB-Mid-server-xxxx", midtrans.Sandbox)
    
    // Charge GoPay
    resp, err := c.ChargeTransaction(&coreapi.ChargeReq{
        PaymentType: coreapi.PaymentTypeGopay,
        TransactionDetails: midtrans.TransactionDetails{
            OrderID:  "ORDER-101",
            GrossAmt: 100000,
        },
    })
    if err != nil {
        panic(err)
    }
    fmt.Println(resp)
}
```

## Notification Handler
```go
package main

import (
    "crypto/sha512"
    "encoding/json"
    "fmt"
    "net/http"
)

var serverKey = "SB-Mid-server-xxxx"

func verifySignature(orderID, statusCode, grossAmount, signature string) bool {
    raw := orderID + statusCode + grossAmount + serverKey
    hash := sha512.Sum512([]byte(raw))
    return fmt.Sprintf("%x", hash) == signature
}

func notificationHandler(w http.ResponseWriter, r *http.Request) {
    var notification map[string]interface{}
    json.NewDecoder(r.Body).Decode(&notification)
    
    orderID := notification["order_id"].(string)
    statusCode := notification["status_code"].(string)
    grossAmount := notification["gross_amount"].(string)
    signatureKey := notification["signature_key"].(string)
    transactionStatus := notification["transaction_status"].(string)
    
    if !verifySignature(orderID, statusCode, grossAmount, signatureKey) {
        http.Error(w, "Invalid signature", 403)
        return
    }
    
    switch transactionStatus {
    case "capture", "settlement":
        // Payment success
    case "cancel", "deny", "expire":
        // Payment failed
    case "pending":
        // Waiting for payment
    }
    
    w.WriteHeader(200)
    json.NewEncoder(w).Encode(map[string]string{"status": "ok"})
}
```
""",

    "php": """
# PHP Midtrans Integration

## Installation
```bash
composer require midtrans/midtrans-php
```

## Configuration
```php
\\Midtrans\\Config::$serverKey = 'SB-Mid-server-xxxx';
\\Midtrans\\Config::$clientKey = 'SB-Mid-client-xxxx';
\\Midtrans\\Config::$isProduction = false;
\\Midtrans\\Config::$isSanitized = true;
\\Midtrans\\Config::$is3ds = true;
```

## Snap Integration
```php
$params = [
    'transaction_details' => [
        'order_id' => 'ORDER-101',
        'gross_amount' => 100000,
    ],
    'customer_details' => [
        'first_name' => 'Budi',
        'email' => 'budi@example.com',
        'phone' => '081223323423',
    ],
    'item_details' => [[
        'id' => 'ITEM1',
        'price' => 100000,
        'quantity' => 1,
        'name' => 'Product',
    ]]
];

$snapToken = \\Midtrans\\Snap::getSnapToken($params);
// Use $snapToken in frontend
```

## Notification Handler
```php
$notif = new \\Midtrans\\Notification();

$transaction = $notif->transaction_status;
$type = $notif->payment_type;
$orderId = $notif->order_id;
$fraud = $notif->fraud_status;

if ($transaction == 'capture') {
    if ($type == 'credit_card') {
        if ($fraud == 'accept') {
            // Payment accepted
        }
    }
} else if ($transaction == 'settlement') {
    // Payment settled
} else if ($transaction == 'pending') {
    // Waiting for payment
} else if (in_array($transaction, ['deny', 'cancel', 'expire'])) {
    // Payment failed
}

http_response_code(200);
echo json_encode(['status' => 'ok']);
```

## Signature Verification (Manual)
```php
function verifySignature($orderId, $statusCode, $grossAmount, $serverKey, $signature) {
    $raw = $orderId . $statusCode . $grossAmount . $serverKey;
    $calculated = hash('sha512', $raw);
    return $calculated === $signature;
}
```
"""
}

# =============================================================================
# PAYMENT LINK API
# =============================================================================

PAYMENT_LINK_GUIDE = """
# Payment Link API Guide

## Overview
Payment Links allow you to create shareable payment URLs without coding a frontend.
Share via email, chat, social media, etc.

## Base URL
- Sandbox: `https://api.sandbox.midtrans.com`
- Production: `https://api.midtrans.com`

## Create Payment Link
```
POST /v1/payment-links
```

### Request Body
```json
{
  "transaction_details": {
    "order_id": "ORDER-LINK-101",
    "gross_amount": 100000,
    "payment_link_id": "payment-link-101"
  },
  "credit_card": {
    "secure": true
  },
  "usage_limit": 1,
  "expiry": {
    "start_time": "2024-01-01 12:00:00 +0700",
    "duration": 7,
    "unit": "days"
  },
  "item_details": [
    {
      "id": "ITEM1",
      "name": "Product",
      "price": 100000,
      "quantity": 1
    }
  ],
  "customer_details": {
    "first_name": "Budi",
    "email": "budi@example.com",
    "phone": "081223323423"
  },
  "custom_field1": "Custom data",
  "callbacks": {
    "finish": "https://yoursite.com/finish"
  }
}
```

### Response
```json
{
  "order_id": "ORDER-LINK-101",
  "payment_url": "https://app.sandbox.midtrans.com/payment-links/payment-link-101"
}
```

## Get Payment Link Details
```
GET /v1/payment-links/{order_id}
```

## Delete Payment Link
```
DELETE /v1/payment-links/{order_id}
```

## Notes
- `usage_limit`: How many times the link can be used (default: unlimited)
- `payment_link_id`: Custom slug for the URL
- Payment links create Snap-like payment experience
- Share the `payment_url` with customers
"""

# =============================================================================
# INVOICING API
# =============================================================================

INVOICING_GUIDE = """
# Invoicing API Guide

## Overview
Create and manage invoices programmatically.

## Base URL
- Sandbox: `https://api.sandbox.midtrans.com`
- Production: `https://api.midtrans.com`

## Create Invoice
```
POST /v1/invoices
```

### Request Body
```json
{
  "order_id": "INV-101",
  "invoice_number": "INV-2024-001",
  "due_date": "2024-01-15 23:59:59 +0700",
  "customer_details": {
    "id": "CUST-001",
    "name": "Budi Utomo",
    "email": "budi@example.com",
    "phone": "081223323423"
  },
  "item_details": [
    {
      "item_id": "ITEM-1",
      "description": "Product A",
      "quantity": 2,
      "price": 50000
    }
  ],
  "amount": 100000,
  "payment_type": "payment_link",
  "notes": "Please complete payment before due date"
}
```

## Get Invoice
```
GET /v1/invoices/{invoice_id}
```

## Void Invoice
```
PATCH /v1/invoices/{invoice_id}
```

Request body:
```json
{
  "status": "void"
}
```

## Invoice Notification
Midtrans sends notifications when invoice payment status changes.
Handle the same way as regular payment notifications.
"""

# =============================================================================
# MERCHANT BALANCE API
# =============================================================================

MERCHANT_BALANCE_GUIDE = """
# Merchant Balance Mutation API

## Overview
Query merchant balance mutations (transactions affecting your Midtrans balance).

## Base URL
- Production: `https://api.midtrans.com`

## Endpoint
```
GET /v1/merchants/{merchant_id}/balance/mutations
```

## Headers
```
Authorization: Basic {base64(server_key:)}
Content-Type: application/json
Accept: application/json
```

## Query Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| from_date | String | Yes | Start date (yyyy-MM-dd) |
| to_date | String | Yes | End date (yyyy-MM-dd) |
| page | Integer | No | Page number (default: 1) |
| per_page | Integer | No | Items per page (default: 10, max: 100) |

## Note
This API is primarily for Production environment. Check Midtrans dashboard 
for your merchant_id.
"""

# =============================================================================
# COMPLETE DOCUMENTATION MAP
# =============================================================================

DOCUMENTATION_MAP = """
# Midtrans Documentation Map

## Quick Links

### Getting Started
- Overview & Products
- Authorization (API Keys & Basic Auth)
- HTTP Request (Base URLs, Headers)
- Sandbox Testing Credentials

### Integration Methods
1. **Snap** (Recommended) - Pre-built payment UI
2. **Core API** - Direct API, custom UI
3. **Payment Link** - No-code, shareable URLs
4. **Subscription** - Recurring payments

### Payment Methods (Core API)
- Credit/Debit Card (Visa, Mastercard, JCB, Amex)
- Bank Transfer: BCA VA, BNI VA, BRI VA, Permata VA, CIMB VA, Mandiri Bill
- E-Wallet: GoPay, ShopeePay, QRIS, OVO, DANA
- Over the Counter: Indomaret, Alfamart
- Cardless Credit: Akulaku PayLater, Kredivo

### Transaction Management
- Charge Transaction (POST /v2/charge)
- Get Transaction Status (GET /v2/{id}/status)
- Cancel Transaction (POST /v2/{id}/cancel)
- Expire Transaction (POST /v2/{id}/expire)
- Refund Transaction (POST /v2/{id}/refund)
- Direct Refund (POST /v2/{id}/refund/online/direct)
- Capture (POST /v2/capture) - Card pre-auth only

### Subscription API
- Create / Get / Update / Enable / Disable / Cancel subscriptions
- Credit Card & GoPay subscription support

### Notification Handling
- Webhook setup
- Signature verification
- Transaction status mapping
- Best practices

### JSON Objects Reference
- transaction_details, customer_details, item_details
- seller_details, custom_expiry
- credit_card, gopay, shopeepay, qris, ovo
- bank_transfer, echannel (Mandiri), cstore
- action_object, va_number

### Status Codes
- 2xx (Success)
- 3xx (Redirect/Pending)
- 4xx (Client Error)
- 5xx (Server Error)

### Implementation Examples
- Python (Flask, FastAPI, manual)
- Django (Views, DRF ViewSets, service layer, Snap template)
- Node.js (Express)
- Go
- PHP

### Additional APIs
- Payment Link (Create, Get, Delete)
- Invoicing (Create, Get, Void)
- Merchant Balance Mutation
- BIN API (Card BIN lookup)
- Point Inquiry (Card reward points)
- GoPay Tokenization (Account linking)

### Official Docs
- https://docs.midtrans.com/
- https://docs.midtrans.com/reference (API Reference)
- https://docs.midtrans.com/docs (Guides)
"""
