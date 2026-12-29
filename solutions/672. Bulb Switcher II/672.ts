function flipLights(n: number, presses: number): number {
    const ops = [0b111111, 0b010101, 0b101010, 0b100100];
    n = Math.min(n, 6);
    const vis = new Set<number>();
    for (let mask = 0; mask < 1 << 4; ++mask) {
        let cnt = 0;
        for (let x = mask; x > 0; x &= x - 1) {
            ++cnt;
        }
        if (cnt <= presses && cnt % 2 === presses % 2) {
            let t = 0;
            for (let i = 0; i < 4; ++i) {
                if ((mask >> i) & 1) {
                    t ^= ops[i];
                }
            }
            t &= (1 << 6) - 1;
            t >>= 6 - n;
            vis.add(t);
        }
    }
    return vis.size;
}
