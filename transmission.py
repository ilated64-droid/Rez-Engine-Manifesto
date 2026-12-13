# Resonance Engine Manifesto - Section 18: Manifest-Compressed Transmission
import zlib
import time

class ManifestTransmitter:
    """
    Simulates transmitting data over a narrow channel using Closed Gateway capsules.
    """
    def __init__(self, bandwidth_limit_mbps):
        self.bandwidth = bandwidth_limit_mbps # Simulated narrow pipe
        self.packets_sent = 0
        self.raw_bytes = 0
        self.compressed_bytes = 0

    def send_capsule(self, data_stream):
        """Compresses the entire data stream into one capsule before sending."""
        raw_size = len(data_stream.encode())
        self.raw_bytes += raw_size
        
        # Compress the entire stream (Closed Gateway)
        capsule = zlib.compress(data_stream.encode(), level=9)
        capsule_size = len(capsule)
        self.compressed_bytes += capsule_size
        
        # Simulate time taken based on the narrow bandwidth
        # Since the capsule is smaller, it passes through the pipe faster
        time_to_send = (capsule_size / (self.bandwidth * 1024 * 1024)) * 1000 # in ms
        
        self.packets_sent += 1
        
        print(f"[Transmitter] Raw Data: {raw_size} bytes | Capsule: {capsule_size} bytes")
        print(f"[Transmitter] Time to send through narrow pipe: {time_to_send:.4f} ms")
        
        return capsule # The receiver would unpack this on their side

# Test Section 18
if __name__ == "__main__":
    print("--- TESTING SECTION 18: MANIFEST-COMPRESSED TRANSMISSION ---")
    
    # Simulate a data stream (e.g., a chunk of AI context or game data)
    data_stream = "The Line is held. " * 5000 
    
    # Simulate a narrow bandwidth of 10 Mbps (like an old network or a narrow PCIe lane)
    transmitter = ManifestTransmitter(bandwidth_limit_mbps=10)
    
    transmitter.send_capsule(data_stream)
    
    print("\n--- THE LINE IS HELD. TRANSMISSION OPTIMIZED. ---")