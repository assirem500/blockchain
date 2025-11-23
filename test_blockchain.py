"""
Test Suite for Mini Blockchain
Demonstrates various test cases and functionality
"""

from blockchain import Blockchain, Block
import time


def test_block_creation():
    print("\n" + "="*70)
    print("TEST 1: Block Creation")
    print("="*70)
    
    block = Block(0, "2025-11-21", "Test Data", "0")
    
    assert block.index == 0
    assert block.data == "Test Data"
    assert block.previous_hash == "0"
    assert block.nonce == 0
    assert len(block.hash) == 64
    
    print("Block created successfully")
    print(f"   Index: {block.index}")
    print(f"   Data: {block.data}")
    print(f"   Hash length: {len(block.hash)} characters")
    print("TEST PASSED")


def test_hash_consistency():
    print("\n" + "="*70)
    print("TEST 2: Hash Consistency")
    print("="*70)
    
    block = Block(1, "2025-11-21", "Consistent Test", "prev_hash")
    
    hash1 = block.calculate_hash()
    hash2 = block.calculate_hash()
    
    assert hash1 == hash2, "Hash should be consistent for same data"
    
    print("Hash calculation is consistent")
    print(f"   Hash 1: {hash1[:32]}...")
    print(f"   Hash 2: {hash2[:32]}...")
    print(f"   Match: {hash1 == hash2}")
    print("TEST PASSED")


def test_hash_changes_with_data():
    print("\n" + "="*70)
    print("TEST 3: Hash Changes with Data")
    print("="*70)
    
    block1 = Block(1, "2025-11-21", "Data A", "prev_hash")
    block2 = Block(1, "2025-11-21", "Data B", "prev_hash")
    
    assert block1.hash != block2.hash, "Different data should produce different hashes"
    
    print("Hash changes with data modification")
    print(f"   Block 1 data: '{block1.data}'")
    print(f"   Block 1 hash: {block1.hash[:32]}...")
    print(f"   Block 2 data: '{block2.data}'")
    print(f"   Block 2 hash: {block2.hash[:32]}...")
    print(f"   Different: {block1.hash != block2.hash}")
    print("TEST PASSED")


def test_mining_difficulty():
    print("\n" + "="*70)
    print("TEST 4: Mining with Different Difficulties")
    print("="*70)
    
    difficulties = [1, 2, 3]
    
    for diff in difficulties:
        block = Block(0, "2025-11-21", f"Mining Test Difficulty {diff}", "0")
        start_time = time.time()
        block.mine_block(diff)
        end_time = time.time()
        
        target = "0" * diff
        assert block.hash[:diff] == target, f"Hash should start with {diff} zeros"
        
        print(f"\n   Difficulty {diff}:")
        print(f"   Hash: {block.hash[:20]}...")
        print(f"   Nonce: {block.nonce}")
        print(f"   Time: {end_time - start_time:.4f}s")
    
    print("\nTEST PASSED")


def test_blockchain_creation():
    print("\n" + "="*70)
    print("TEST 5: Blockchain Creation")
    print("="*70)
    
    blockchain = Blockchain(difficulty=2)
    
    assert len(blockchain.chain) == 1, "Blockchain should start with genesis block"
    assert blockchain.chain[0].index == 0, "Genesis block should have index 0"
    assert blockchain.chain[0].data == "Genesis Block", "Genesis block should have correct data"
    
    print("Blockchain created successfully")
    print(f"   Blocks in chain: {len(blockchain.chain)}")
    print(f"   Genesis block index: {blockchain.chain[0].index}")
    print(f"   Genesis block data: {blockchain.chain[0].data}")
    print("TEST PASSED")


def test_adding_blocks():
    print("\n" + "="*70)
    print("TEST 6: Adding Blocks")
    print("="*70)
    
    blockchain = Blockchain(difficulty=2)
    initial_length = len(blockchain.chain)
    
    blockchain.add_block("Test Block 1")
    blockchain.add_block("Test Block 2")
    
    assert len(blockchain.chain) == initial_length + 2, "Should have 2 more blocks"
    assert blockchain.chain[1].previous_hash == blockchain.chain[0].hash, "Block 1 should link to genesis"
    assert blockchain.chain[2].previous_hash == blockchain.chain[1].hash, "Block 2 should link to block 1"
    
    print("Blocks added successfully")
    print(f"   Total blocks: {len(blockchain.chain)}")
    print(f"   Block 1 links to genesis: {blockchain.chain[1].previous_hash == blockchain.chain[0].hash}")
    print(f"   Block 2 links to block 1: {blockchain.chain[2].previous_hash == blockchain.chain[1].hash}")
    print("TEST PASSED")


def test_valid_chain():
    print("\n" + "="*70)
    print("TEST 7: Valid Chain Validation")
    print("="*70)
    
    blockchain = Blockchain(difficulty=2)
    blockchain.add_block("Block 1")
    blockchain.add_block("Block 2")
    
    is_valid = blockchain.is_chain_valid()
    
    assert is_valid == True, "Valid blockchain should pass validation"
    
    print("Blockchain validation successful")
    print("TEST PASSED")


def test_tampering_detection():
    print("\n" + "="*70)
    print("TEST 8: Tampering Detection")
    print("="*70)
    
    blockchain = Blockchain(difficulty=2)
    blockchain.add_block("Original Block")
    blockchain.add_block("Another Block")
    
    assert blockchain.is_chain_valid() == True, "Chain should be valid initially"
    print("Chain is valid before tampering")
    
    original_data = blockchain.chain[1].data
    blockchain.chain[1].data = "Tampered Block"
    
    print(f"   Original data: '{original_data}'")
    print(f"   Tampered data: '{blockchain.chain[1].data}'")
    
    is_valid_after = blockchain.is_chain_valid()
    assert is_valid_after == False, "Chain should be invalid after tampering"
    
    print("Tampering detected successfully")
    print("TEST PASSED")


def test_hash_difficulty_verification():
    print("\n" + "="*70)
    print("TEST 9: Hash Difficulty Verification")
    print("="*70)
    
    blockchain = Blockchain(difficulty=3)
    blockchain.add_block("Test Block")
    
    for block in blockchain.chain:
        target = "0" * blockchain.difficulty
        assert block.hash[:blockchain.difficulty] == target, "Hash should meet difficulty"
        print(f"   Block {block.index}: {block.hash[:10]}... OK")
    
    print("All blocks meet difficulty requirement")
    print("TEST PASSED")


def test_performance_comparison():
    print("\n" + "="*70)
    print("TEST 10: Performance Comparison")
    print("="*70)
    
    print("\n   Creating blockchains with different difficulties...")
    print("   (This may take a moment)\n")
    
    results = []
    
    for diff in [1, 2, 3, 4]:
        start_time = time.time()
        blockchain = Blockchain(difficulty=diff)
        blockchain.add_block("Performance Test Block")
        end_time = time.time()
        
        total_time = end_time - start_time
        results.append((diff, total_time))
        
        print(f"   Difficulty {diff}: {total_time:.4f}s")
    
    print("\nPerformance comparison complete")
    print("TEST PASSED")


def run_all_tests():
    print("\n" + "*"*35)
    print(" "*20 + "MINI BLOCKCHAIN TEST SUITE")
    print("*"*35)
    
    tests = [
        test_block_creation,
        test_hash_consistency,
        test_hash_changes_with_data,
        test_mining_difficulty,
        test_blockchain_creation,
        test_adding_blocks,
        test_valid_chain,
        test_tampering_detection,
        test_hash_difficulty_verification,
        test_performance_comparison
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"\nTEST FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"\nTEST ERROR: {e}")
            failed += 1
    
    print("\n" + "="*70)
    print(" "*25 + "TEST SUMMARY")
    print("="*70)
    print(f"Total Tests: {len(tests)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Success Rate: {(passed/len(tests)*100):.1f}%")
    print("="*70)
    
    if failed == 0:
        print("\nALL TESTS PASSED!")
    else:
        print(f"\nWARNING:  {failed} test(s) failed. Please review.")
    
    print("\n" + "*"*35 + "\n")


if __name__ == "__main__":
    run_all_tests()
