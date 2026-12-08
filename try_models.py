from desk.models import Complaint

good = Complaint(
    complaint_id="C101", customer_id="SB1001" , channel="app",\
    text="please block my card now"

)
print(good)

bad = Complaint(
     complaint_id="C101", customer_id="1001" , channel="fax",\
        text="help"   
)
print(bad)