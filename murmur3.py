def murmur3_64(data, seed=0):

    if isinstance(data, str):
        data = data.encode('utf-8')

    length = len(data)
    h = seed

    c1 = 0x87c37b91114253d5
    c2 = 0x4cf5ad432745937f
    
    n_blocks = length // 8
    for i in range(0, n_blocks * 8, 8):
        k = int.from_bytes(data[i:i+8], 'little')
        
        k = (k * c1) & 0xFFFFFFFFFFFFFFFF
        k = ((k << 31) | (k >> 33)) & 0xFFFFFFFFFFFFFFFF
        k = (k * c2) & 0xFFFFFFFFFFFFFFFF
        
        h ^= k
        h = ((h << 27) | (h >> 37)) & 0xFFFFFFFFFFFFFFFF
        h = (h * 5 + 0x52dce729) & 0xFFFFFFFFFFFFFFFF

    tail_index = n_blocks * 8
    k_tail = 0
    remaining = length % 8
    
    if remaining > 0:
        for i in range(remaining):
            k_tail |= data[tail_index + i] << (8 * i)
        
        k_tail = (k_tail * c1) & 0xFFFFFFFFFFFFFFFF
        k_tail = ((k_tail << 31) | (k_tail >> 33)) & 0xFFFFFFFFFFFFFFFF
        k_tail = (k_tail * c2) & 0xFFFFFFFFFFFFFFFF
        h ^= k_tail

    h ^= length
    h ^= (h >> 33)
    h = (h * 0xff51afd7ed558ccd) & 0xFFFFFFFFFFFFFFFF
    h ^= (h >> 33)
    h = (h * 0xc4ceb9fe1a85ec53) & 0xFFFFFFFFFFFFFFFF
    h ^= (h >> 33)
    
    return h