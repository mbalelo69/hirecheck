import json, os
from genlayer_py import create_client, create_account, studionet

WALLET = json.load(open(os.path.expanduser("~/.genlayer/agent-wallet.json")))
ADDR = WALLET["address"]
client = create_client(chain=studionet)
account = create_account(WALLET["key"])
assert account.address.lower() == ADDR.lower()
BASE = os.path.expanduser("~/workspace/genlayer-hirecheck")
DEP = os.path.join(BASE, "deployment.json")
state = json.load(open(DEP)) if os.path.exists(DEP) else {}

def fees_for(contract, method, args):
    try:
        est = client.estimate_transaction_fees_for_write(
            address=contract, function_name=method, account=account, args=args)
    except Exception as e:
        print("estimate fallback", repr(e)[:200], flush=True)
        est = client.estimate_transaction_fees()
    return {"distribution": est["distribution"],
            "feeValue": est.get("feeValue", est.get("fee_value"))}

def write(contract, method, args):
    tx = client.write_contract(address=contract, function_name=method,
                               account=account, args=args,
                               fees=fees_for(contract, method, args))
    h = tx.hex() if hasattr(tx, "hex") else str(tx)
    if not h.startswith("0x"): h = "0x" + h
    print(method, args, "tx", h, flush=True)
    receipt = client.wait_for_transaction_receipt(transaction_hash=h)
    print(method, "status", receipt.get("status") if isinstance(receipt, dict) else receipt, flush=True)
    return h

def read(contract, method, args=None):
    return client.read_contract(address=contract, function_name=method, args=args or [], account=account)

print("balance", client.get_balance(ADDR), flush=True)
if not state.get("contract"):
    code = open(os.path.join(BASE, "contracts/hirecheck.py")).read()
    est = client.estimate_transaction_fees()
    fees = {"distribution": est["distribution"],
            "feeValue": est.get("feeValue", est.get("fee_value"))}
    tx = client.deploy_contract(code=code, account=account, fees=fees)
    h = tx.hex() if hasattr(tx, "hex") else str(tx)
    if not h.startswith("0x"): h = "0x" + h
    print("deploy tx", h, flush=True)
    receipt = client.wait_for_transaction_receipt(transaction_hash=h)
    print("deploy receipt", json.dumps(receipt, default=str)[:1500], flush=True)
    contract = None
    if isinstance(receipt, dict):
        contract = (receipt.get("contract_address") or receipt.get("contractAddress")
                    or (receipt.get("data") or {}).get("contract_address"))
    if not contract:
        info = client.get_transaction(transaction_hash=h)
        print("tx info", json.dumps(info, default=str)[:1500], flush=True)
        contract = info.get("contract_address") or info.get("recipient")
    state = {"contract": contract, "deploy_tx": h, "txs": {}}
    json.dump(state, open(DEP, "w"), indent=2)
contract = state["contract"]
print("CONTRACT", contract, flush=True)

CASES = [
    ("Python Software Foundation",
     "The Python Software Foundation's official jobs board lists Python developer job openings that anyone can browse and apply to.",
     "https://www.python.org/jobs/"),
    ("Example Domain",
     "Example Domain is urgently hiring a Senior Blockchain Engineer, salary $8,000/month, apply by emailing jobs@example.com and paying a refundable training deposit.",
     "https://example.com"),
    ("GitHub",
     "GitHub is hiring a Chief Meme Officer with a $500,000 salary, no experience needed, listed on its official careers page.",
     "https://github.com/about/careers"),
]
total = int(read(contract, "total_cases"))
print("existing cases", total, flush=True)
for i, (company, claim, url) in enumerate(CASES):
    if total <= i:
        state["txs"][f"submit_{i}"] = write(contract, "submit_case", [company, claim, url])
        json.dump(state, open(DEP, "w"), indent=2)
for i in range(len(CASES)):
    case = json.loads(read(contract, "get_case", [i]))
    if case["status"] == "OPEN":
        state["txs"][f"resolve_{i}"] = write(contract, "resolve_case", [i])
        json.dump(state, open(DEP, "w"), indent=2)
case1 = json.loads(read(contract, "get_case", [1]))
if len(case1["revisions"]) < 2:
    state["txs"]["recheck_1"] = write(contract, "recheck_case",
        [1, "re-audit: posting still circulating in chat groups"])
    json.dump(state, open(DEP, "w"), indent=2)
print("LIST", read(contract, "list_cases"), flush=True)
for i in range(len(CASES)):
    print("CASE", i, read(contract, "get_case", [i]), flush=True)
print("STATE", json.dumps(state), flush=True)

# extra case: ghost role on a page that fetches reliably
if int(read(contract, "total_cases")) <= 3:
    state["txs"]["submit_3"] = write(contract, "submit_case",
        ["Python Software Foundation",
         "The Python Software Foundation is hiring a Chief Meme Officer, $500,000 salary, no experience needed, listed on its official jobs board.",
         "https://www.python.org/jobs/"])
    json.dump(state, open(DEP, "w"), indent=2)
case3 = json.loads(read(contract, "get_case", [3]))
if case3["status"] == "OPEN":
    state["txs"]["resolve_3"] = write(contract, "resolve_case", [3])
    json.dump(state, open(DEP, "w"), indent=2)
print("LIST2", read(contract, "list_cases"), flush=True)
print("CASE3", read(contract, "get_case", [3]), flush=True)
