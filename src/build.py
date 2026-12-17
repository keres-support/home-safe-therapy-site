"""Builds ../index.html from index.src.html: adds the logo shapes, the FAQ and the search markup.
Run: python3 src/build.py"""
import base64,json,html,pathlib
D=str(pathlib.Path(__file__).resolve().parent.parent)+'/'
s=open(D+'src/index.src.html').read()
b=lambda f:'url(data:image/png;base64,'+base64.b64encode(open(D+'img/'+f,'rb').read()).decode()+')'
s=s.replace('/*MASKS*/',';'.join(f'--m-{k}:{b(f)}' for k,f in dict(house='house-mark.png',bath='q-bath.png',pets='q-pets.png',kitchen='q-kitchen.png',stairs='q-stairs.png').items()))
F=[
("Do I need a doctor’s referral for in-home occupational therapy?","With Medicare, you don’t need a referral to contact Home Safe and have an evaluation. You do need one to continue care after the evaluation. If you’re not sure about your situation, call or text (973) 587-2581 and we’ll talk it through."),
("Does Medicare cover it, and what insurance do you take?","Home Safe Therapy Solutions accepts Medicare and Medicare Advantage. Share your insurance information and we’ll help you check your eligibility and any out-of-pocket cost before you start."),
("Do I have to be homebound?","No. Home Safe is not a home health agency and has no homebound requirement. You can still drive and go out and have therapy at home."),
("What happens at the first visit?","Nikki does a full assessment at your home. She goes over your medical history, what’s been difficult, your routine and your goals, then writes a treatment plan for you."),
("How do I know if I need occupational therapy?","Occupational therapy can help if you’re recovering from an injury, living with a long-term condition, or finding everyday things like bathing, dressing, cooking or stairs harder than they used to be. If you’re not sure, ask us."),
("How many sessions will I need?","It depends on your condition, your overall health and your goals. Some people do well after a few sessions, and others need ongoing care. Nikki gives you a plan after the evaluation and adjusts it as you progress."),
("How should I get ready for a visit?","Have a clear, safe space where you and Nikki can work together. She brings the equipment, and will tell you if your plan needs anything else."),
("What areas do you serve?","Sussex, Morris and Passaic Counties in New Jersey."),
]
s=s.replace('<!--FAQ-->',''.join(f'<details{" open" if i==0 else ""}><summary>{html.escape(q,0)}</summary><p>{html.escape(a,0)}</p></details>' for i,(q,a) in enumerate(F)))
U='https://myhomesafetherapy.com/'
svc=["Daily living skills training","Home safety evaluation","PWR!Moves therapy for Parkinson’s disease","Caregiver education and support","Chronic condition management"]
ld={"@context":"https://schema.org","@graph":[
{"@type":["MedicalBusiness","LocalBusiness"],"@id":U+"#business","name":"Home Safe Therapy Solutions","url":U,"description":"In-home occupational therapy in Sussex, Morris and Passaic Counties, New Jersey. No homebound requirement.","telephone":"+1-973-587-2581","faxNumber":"+1-973-352-6453","email":"nikki@myhomesafetherapy.com","address":{"@type":"PostalAddress","addressLocality":"Franklin","addressRegion":"NJ","addressCountry":"US"},"areaServed":[{"@type":"AdministrativeArea","name":f"{c} County, New Jersey"} for c in ("Sussex","Morris","Passaic")],"openingHoursSpecification":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"18:00"},"paymentAccepted":"Medicare, Medicare Advantage","employee":{"@id":U+"#nikki"},"hasOfferCatalog":{"@type":"OfferCatalog","name":"Occupational therapy services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":x}} for x in svc]}},
{"@type":"Person","@id":U+"#nikki","name":"Nikki Flynn","honorificSuffix":"MS, OTR/L","jobTitle":"Occupational therapist","worksFor":{"@id":U+"#business"},"knowsAbout":["Occupational therapy","Home safety","PWR!Moves","Parkinson’s disease"]},
{"@type":"FAQPage","@id":U+"#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in F]}]}
s=s.replace('/*LD*/','<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>')
open(D+'index.html','w').write(s); print(len(s)//1024,'KB')
