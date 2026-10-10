use std::time::Instant;

#[inline(always)]
struct Lcg {
    value: u32,
}
impl Lcg {
    #[inline(always)]
    fn new(seed: u32) -> Self {
        Self { value: seed }
    }
    #[inline(always)]
    fn next(&mut self) -> u32 {
        // value = (a * value + c) % 2^32
        self.value = self.value.wrapping_mul(1_664_525).wrapping_add(1_013_904_223);
        self.value
    }
}

#[inline(always)]
fn max_subarray_sum_stream(n: usize, seed: u32, min_val: i128, max_val: i128) -> i128 {
    let mut lcg = Lcg::new(seed);
    let range_len_u64 = ((max_val - min_val + 1) as u128) as u64;

    if n == 0 {
        return i128::MIN;
    }

    // First element
    let first = min_val + (lcg.next() as u64 % range_len_u64) as i128;
    let mut max_ending_here = first;
    let mut max_so_far = first;

    // Remaining elements
    for _ in 1..n {
        let x = min_val + (lcg.next() as u64 % range_len_u64) as i128;
        let sum = max_ending_here + x;
        if x > sum {
            max_ending_here = x;
        } else {
            max_ending_here = sum;
        }
        if max_ending_here > max_so_far {
            max_so_far = max_ending_here;
        }
    }
    max_so_far
}

#[inline(always)]
fn total_max_subarray_sum(n: usize, initial_seed: u32, min_val: i128, max_val: i128) -> i128 {
    let mut total_sum: i128 = 0;
    let mut lcg_gen = Lcg::new(initial_seed);
    for _ in 0..20 {
        let seed = lcg_gen.next();
        total_sum += max_subarray_sum_stream(n, seed, min_val, max_val);
    }
    total_sum
}

fn main() {
    // Parameters
    let n: usize = 10_000;
    let initial_seed: u32 = 42;
    let min_val: i128 = -10;
    let max_val: i128 = 10;

    // Timing
    let start_time = Instant::now();
    let result = total_max_subarray_sum(n, initial_seed, min_val, max_val);
    let elapsed = start_time.elapsed().as_secs_f64();

    println!("Total Maximum Subarray Sum (20 runs): {}", result);
    println!("Execution Time: {:.6} seconds", elapsed);
}