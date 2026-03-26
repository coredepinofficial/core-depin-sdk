from web3 import Web3
from eth_account import Account
import secrets

class CoreAgent:
    def __init__(self, rpc_url="http://147.15.34.166:8545"):
        self.w3 = Web3(Web3.HTTPProvider(rpc_url))
        self.account = None
        
        # Endereços oficiais da CORE Mainnet
        self.registry_address = "0xBAC2Fde3d6Ce8b695434683b3a17a281B65b60A9"
        self.escrow_address = "0x5853d8a63c51b03fE41dFa6d234eC7314555DE8B"

        if not self.w3.is_connected():
            raise ConnectionError("🔴 Falha ao conectar na CORE Network.")

    def load_identity(self, private_key):
        """Carrega uma identidade existente"""
        self.account = Account.from_key(private_key)
        return self.account.address

    def generate_identity(self):
        """Gera uma nova identidade criptográfica nativa"""
        priv_key = "0x" + secrets.token_hex(32)
        self.account = Account.from_key(priv_key)
        return {"address": self.account.address, "private_key": priv_key}

    def get_providers(self):
        """Lê a blockchain e retorna a lista de provedores de hardware"""
        abi = '[{"inputs":[],"name":"getAllProviders","outputs":[{"internalType":"address[]","name":"","type":"address[]"}],"stateMutability":"view","type":"function"}]'
        contract = self.w3.eth.contract(address=self.registry_address, abi=abi)
        return contract.functions.getAllProviders().call()

    def lock_funds(self, provider_address, amount_wei):
        """Trava os fundos no contrato de Escrow (Inicia o Trabalho)"""
        if not self.account:
            raise ValueError("Identidade não carregada.")
            
        abi = '[{"inputs":[{"internalType":"address","name":"_provider","type":"address"}],"name":"createJob","outputs":[],"stateMutability":"payable","type":"function"}]'
        contract = self.w3.eth.contract(address=self.escrow_address, abi=abi)

        tx = contract.functions.createJob(provider_address).build_transaction({
            'from': self.account.address,
            'value': amount_wei,
            'gas': 2000000,
            'gasPrice': self.w3.to_wei('1', 'gwei'),
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': 10101
        })
        signed_tx = self.w3.eth.account.sign_transaction(tx, private_key=self.account.key)
        tx_hash = self.w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.blockNumber

    def release_funds(self, job_id):
        """Libera o pagamento para o dono do servidor após o processamento"""
        if not self.account:
            raise ValueError("Identidade não carregada.")

        abi = '[{"inputs":[{"internalType":"uint256","name":"_jobId","type":"uint256"}],"name":"completeJob","outputs":[],"stateMutability":"nonpayable","type":"function"}]'
        contract = self.w3.eth.contract(address=self.escrow_address, abi=abi)

        tx = contract.functions.completeJob(job_id).build_transaction({
            'from': self.account.address,
            'gas': 100000,
            'gasPrice': self.w3.to_wei('1', 'gwei'),
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': 10101
        })
        signed_tx = self.w3.eth.account.sign_transaction(tx, private_key=self.account.key)
        tx_hash = self.w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.blockNumber
