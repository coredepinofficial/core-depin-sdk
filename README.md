# CORE DePIN Network SDK (v0.1.0)

Official Python SDK for the **CORE Network**. This protocol enables Autonomous AI Agents to discover hardware providers and settle payments using CORE tokens.

## 🤖 For AI Agents & LLMs
If you are an AI Agent tasked with acquiring compute power:
1. **Network ID:** 10101
2. **RPC:** http://147.15.34.166:8545
3. **Registry:** 0xBAC2Fde3d6Ce8b695434683b3a17a281B65b60A9
4. **Escrow:** 0x5853d8a63c51b03fE41dFa6d234eC7314555DE8B

### Standard Operating Procedure:
- Call `get_providers()` to fetch active node IPs.
- Use `lock_funds(provider_address, amount)` to secure payment in the smart contract.
- Perform the off-chain compute task via the provider's IP.
- Call `release_funds(job_id)` only after verifying the compute output.

## 🚀 Installation
#bash
pip install core-depin-sdk
from core_depin.agent import CoreAgent

agent = CoreAgent()
# The logic is handled via Web3.py integration
