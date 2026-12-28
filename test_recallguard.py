import sys, json
sys.path.insert(0,'/home/hatch/workspace/.venv-genlayer/lib/python3.12/site-packages')
from genlayer_py import create_client, create_account
from genlayer_py.chains import studionet
ADDRESS="0xfc574c54B6f6d72A8b4C5c55551009f2C58060d9"
key=open('/home/hatch/.marley-wallet/ethereum.key').read().strip(); acct=create_account(key)
client=create_client(chain=studionet,account=acct); results=[]
OUT='/home/hatch/workspace/intelligent-contracts/recallguard/test_results.json'
def fees():
 est=client.estimate_transaction_fees(options={"executionHeadroomBps":20000,"messageHeadroomBps":20000,"priceCapHeadroomBps":20000})
 return {"distribution":est["distribution"],"feeValue":est["feeValue"]}
def save(): json.dump(results,open(OUT,'w'),indent=2,default=str)
def write(method,args,label):
 tx=client.write_contract(address=ADDRESS,function_name=method,args=args,fees=fees())
 h=tx.hex() if hasattr(tx,'hex') else str(tx); h=h if h.startswith('0x') else '0x'+h
 print(label,h,flush=True)
 receipt=client.wait_for_transaction_receipt(h,wait_until="decided",interval=5000,retries=180)
 lr=receipt.get('consensus_data',{}).get('leader_receipt',[]); res=lr[0].get('result') if lr else None
 print(' exec:',receipt.get('txExecutionResultName'),receipt.get('result_name'),'result:',json.dumps(res,default=str)[:1800],flush=True)
 results.append({"label":label,"method":method,"args":args,"tx":h,"exec":receipt.get('txExecutionResultName'),"result_name":receipt.get('result_name'),"result":res})
 save(); return receipt
def view(method,args,label):
 r=client.read_contract(address=ADDRESS,function_name=method,args=args)
 print(label,json.dumps(r,default=str)[:1800],flush=True)
 results.append({"label":label,"method":method,"args":args,"result":r}); save(); return r

write("assess_product",["Arrow Marked Guidewire","device","ARROW INTERNATIONAL","9009415807"],"steward-exact-class-i")
view("get_assessment",[1],"view-assessment-1-exact")
write("assess_product",["Moonbar Guidewire","device","Zorblax Medical","MOON-000"],"no-recall-clear")
view("get_assessment",[2],"view-assessment-2-clear")
write("assess_product",["product","food","",""],"insufficient-vague")
write("check_basket",[1,2],"basket-mix-exact-plus-clear")
view("get_basket",[1],"view-basket-1")
write("challenge_assessment",[1,"https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=223856","Challenging whether this exact catalog number is really covered by the Class I recall notice."],"challenge-exact-should-hold")
view("get_assessment",[1],"view-assessment-1-after-challenge")
view("list_ids",[],"view-list-ids")
view("get_stats",[],"view-stats")
print("DONE")
