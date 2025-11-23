"""
Mini Blockchain Implementation in Python
A simple but fully functional blockchain using only built-in libraries
"""

import hashlib
import time
from datetime import datetime


class Block:
    """
    Represents a single block in the blockchain.
    
    Attributes:
        index: Position of the block in the chain
        timestamp: Time when the block was created
        data: Information stored in the block
        previous_hash: Hash of the previous block
        nonce: Number used once for proof-of-work
        hash: SHA-256 hash of the block
    """
    
    def __init__(self, index, timestamp, data, previous_hash):
        """Initialize a new block with required attributes."""
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()
    
    def calculate_hash(self):
        """
        Calculate SHA-256 hash of the block.
        
        Concatenates: index, timestamp, data, previous_hash, and nonce
        Returns the hexadecimal digest of the hash
        """
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.nonce}"
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def mine_block(self, difficulty):
        """
        Implement proof-of-work by finding a hash with the required prefix.
        
        Args:
            difficulty: Number of leading zeros required in the hash
        """
        target = "0" * difficulty
        
        print(f"\n⛏️  Mining block {self.index}...")
        start_time = time.time()
        
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        
        end_time = time.time()
        mining_time = end_time - start_time
        
        print(f"✅ Block {self.index} mined successfully!")
        print(f"   Hash: {self.hash}")
        print(f"   Nonce: {self.nonce}")
        print(f"   Time taken: {mining_time:.4f} seconds")
    
    def __str__(self):
        """String representation of the block for printing."""
        return f"""
╔══════════════════════════════════════════════════════════════╗
  Block #{self.index}
╠══════════════════════════════════════════════════════════════╣
  Timestamp: {self.timestamp}
  Data: {self.data}
  Previous Hash: {self.previous_hash[:16]}...
  Nonce: {self.nonce}
  Hash: {self.hash[:16]}...
╚══════════════════════════════════════════════════════════════╝"""


class Blockchain:
    """
    Represents the complete blockchain.
    
    Attributes:
        chain: List of blocks in the blockchain
        difficulty: Mining difficulty (number of leading zeros required)
    """
    
    def __init__(self, difficulty=4):
        """
        Initialize the blockchain with a genesis block.
        
        Args:
            difficulty: Mining difficulty level (default: 4)
        """
        self.chain = []
        self.difficulty = difficulty
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """
        Create the first block in the blockchain.
        The genesis block has no previous hash.
        """
        print("🔗 Creating Genesis Block...")
        genesis_block = Block(0, str(datetime.now()), "Genesis Block", "0")
        genesis_block.mine_block(self.difficulty)
        self.chain.append(genesis_block)
    
    def get_latest_block(self):
        """Return the most recent block in the chain."""
        return self.chain[-1]
    
    def add_block(self, data):
        """
        Add a new block to the blockchain.
        
        Args:
            data: Information to store in the new block
        """
        latest_block = self.get_latest_block()
        new_block = Block(
            index=latest_block.index + 1,
            timestamp=str(datetime.now()),
            data=data,
            previous_hash=latest_block.hash
        )
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
    
    def is_chain_valid(self):
        """
        Validate the entire blockchain.
        
        Checks:
        1. Each block's previous_hash matches the previous block's hash
        2. Hash difficulty is respected (correct number of leading zeros)
        3. Recomputed hash matches the stored hash
        
        Returns:
            Boolean indicating if the chain is valid
        """
        print("\n🔍 Validating blockchain...")
        
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check 1: Verify the stored hash matches recalculated hash
            recalculated_hash = current_block.calculate_hash()
            if current_block.hash != recalculated_hash:
                print(f"❌ Block {i}: Hash mismatch!")
                print(f"   Stored: {current_block.hash}")
                print(f"   Calculated: {recalculated_hash}")
                return False
            
            # Check 2: Verify previous_hash linkage
            if current_block.previous_hash != previous_block.hash:
                print(f"❌ Block {i}: Previous hash mismatch!")
                print(f"   Expected: {previous_block.hash}")
                print(f"   Found: {current_block.previous_hash}")
                return False
            
            # Check 3: Verify hash difficulty
            target = "0" * self.difficulty
            if current_block.hash[:self.difficulty] != target:
                print(f"❌ Block {i}: Does not meet difficulty requirement!")
                print(f"   Required prefix: {target}")
                print(f"   Actual prefix: {current_block.hash[:self.difficulty]}")
                return False
        
        print("✅ Blockchain is valid!")
        return True
    
    def print_chain(self):
        """Print the entire blockchain in a formatted manner."""
        print("\n" + "="*70)
        print(" "*20 + "BLOCKCHAIN CONTENT")
        print("="*70)
        
        for block in self.chain:
            print(block)
        
        print("\n" + "="*70)
        print(f"Total Blocks: {len(self.chain)}")
        print(f"Mining Difficulty: {self.difficulty} leading zeros")
        print("="*70)
    
    def get_chain_stats(self):
        """Display statistics about the blockchain."""
        if len(self.chain) <= 1:
            print("\nNo blocks to analyze (only genesis block exists)")
            return
        
        total_nonces = sum(block.nonce for block in self.chain[1:])  # Exclude genesis
        avg_nonce = total_nonces / (len(self.chain) - 1)
        
        print("\n" + "="*70)
        print(" "*25 + "BLOCKCHAIN STATISTICS")
        print("="*70)
        print(f"Total Blocks: {len(self.chain)}")
        print(f"Mining Difficulty: {self.difficulty} leading zeros")
        print(f"Average Nonce Count: {avg_nonce:.2f}")
        print(f"Total Nonces Computed: {total_nonces}")
        print("="*70)


def demonstrate_blockchain():
    """Main demonstration function."""
    print("\n" + "🔗"*35)
    print(" "*15 + "MINI BLOCKCHAIN DEMONSTRATION")
    print("🔗"*35 + "\n")
    
    # Create blockchain with difficulty 4
    blockchain = Blockchain(difficulty=4)
    
    # Add blocks
    print("\n" + "-"*70)
    print("STEP 1: Adding blocks to the blockchain")
    print("-"*70)
    
    blockchain.add_block("Transaction: Alice sends 10 BTC to Bob")
    blockchain.add_block("Transaction: Bob sends 5 BTC to Charlie")
    blockchain.add_block("Transaction: Charlie sends 2 BTC to David")
    
    # Print the entire chain
    print("\n" + "-"*70)
    print("STEP 2: Displaying the blockchain")
    print("-"*70)
    blockchain.print_chain()
    
    # Validate the chain
    print("\n" + "-"*70)
    print("STEP 3: Validating the blockchain")
    print("-"*70)
    blockchain.is_chain_valid()
    
    # Display statistics
    blockchain.get_chain_stats()
    
    # Demonstrate tampering
    print("\n" + "-"*70)
    print("STEP 4: Demonstrating tampering detection")
    print("-"*70)
    print("\n⚠️  Attempting to tamper with Block 2...")
    print(f"Original data: {blockchain.chain[2].data}")
    
    # Tamper with a block
    blockchain.chain[2].data = "Transaction: Bob sends 50 BTC to Charlie (TAMPERED!)"
    print(f"Tampered data: {blockchain.chain[2].data}")
    
    # Validate again
    print("\n🔍 Validating blockchain after tampering...")
    blockchain.is_chain_valid()
    
    print("\n" + "🔗"*35)
    print(" "*20 + "DEMONSTRATION COMPLETE")
    print("🔗"*35 + "\n")


if __name__ == "__main__":
    demonstrate_blockchain()
