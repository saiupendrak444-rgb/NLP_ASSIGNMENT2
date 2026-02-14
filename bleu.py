from collections import Counter
import math

def ngrams(sequence, n):
    return [tuple(sequence[i:i+n]) for i in range(len(sequence)-n+1)]

def modified_precision(candidate_tokens, references_tokens, n):
    counts = Counter(ngrams(candidate_tokens, n))
    if not counts:
        return 0.0, 0, 0
    max_counts = {}
    for ref in references_tokens:
        ref_counts = Counter(ngrams(ref, n))
        for gram in ref_counts:
            max_counts[gram] = max(max_counts.get(gram,0), ref_counts[gram])
    clipped_counts = {gram: min(count, max_counts.get(gram,0)) for gram, count in counts.items()}
    return (sum(clipped_counts.values()) / sum(counts.values())), sum(clipped_counts.values()), sum(counts.values())

def closest_reference_length(candidate_len, references_tokens):
    ref_lens = [len(r) for r in references_tokens]
    closest = min(ref_lens, key=lambda ref_len: (abs(ref_len - candidate_len), ref_len))
    return closest

def brevity_penalty(c_len, r_len):
    if c_len == 0:
        return 0.0
    if c_len > r_len:
        return 1.0
    return math.exp(1 - (r_len / c_len))

def compute_bleu(candidate, references, max_n=4):
    cand_tokens = candidate.strip().split()
    refs_tokens = [r.strip().split() for r in references]

    precisions = []
    raw = []
    clipped = []
    for n in range(1, max_n+1):
        p, c_clipped, c_total = modified_precision(cand_tokens, refs_tokens, n)
        precisions.append(p)
        clipped.append(c_clipped)
        raw.append(c_total)

    if len(precisions) == 0 or min(precisions) == 0:
        geo_mean = 0.0
    else:
        sum_log = sum((1.0/max_n) * math.log(p) for p in precisions if p>0)
        geo_mean = math.exp(sum_log)

    c_len = len(cand_tokens)
    r_len = closest_reference_length(c_len, refs_tokens) if refs_tokens else 0
    bp = brevity_penalty(c_len, r_len)
    bleu = bp * geo_mean
    return {
        'bleu': bleu,
        'bp': bp,
        'precisions': precisions,
        'clipped_counts': clipped,
        'raw_counts': raw,
        'c_len': c_len,
        'r_len': r_len
    }

def compute_bleu_report(candidates, references):
    reports = []
    for cand in candidates:
        rep = compute_bleu(cand, references)
        rep['candidate'] = cand
        reports.append(rep)
    return reports
