strand = input().upper()

partner_strand = ""

for base in strand:
    match base:
        case 'A':
            partner_strand += 'T'
        case 'T':
            partner_strand += 'A'
        case 'C':
            partner_strand += 'G'
        case 'G':
            partner_strand += 'C'
        case _:
            partner_strand += '?'

print(partner_strand)