import re
MED=r"(?:Time|(?:le )?DNB|Variety|le Miami New Times|la Bristol Historical Association|Mouse Planet|History|Sports Illustrated|Smithsonian(?: Magazine)?|(?:l['’])?EBSCO|l['’]Irish Times|Vanity Fair|le Washington Times|The Collector|le Spectator|la Poetry Foundation|Flickering Myth|ReadyGame|la Shakespeare Birthplace Trust|l['’]Utah History Encyclopedia|BYU Universe|The Village Voice|Famous Trials|History Hit|l['’]American Scholar|CBR|Scientific American|Olympics\.com|Bleacher Report|GamesRadar|Mental Floss|Rolling Stone|Screen Daily|Vice|Essential Vermeer|Grunge|Salt Lake Magazine|Artnet|le Wilson Quarterly|Britannica|WTTW|Fortune|Wharton|Cartoon Research|The Beat|le Science History Institute|NASA|la National Library of Medicine|l['’]Embryo Project|le Daily Maverick|VQR|SBS|Spin|la Forest Hill Society|le Ransom Center|le Deseret News|Axios|la JTA|The Globe|le New Statesman|Inforrm|CBS|Gizmodo|Den of Geek|le Johns Hopkins Magazine|Wired|le Chicago Tribune|ESPN|Collider|Lithub|TheWrap|Deadline|HistoryNet|le Museum of Broadcast Communications|la Kansas Historical Society|People|Oxygen|Brewminate|Messy Nessy Chic|le National Park Service|Hérodote\.net|le Sunday People|The Editorial|le Dictionary of National Biography|Opticon|Archaeology(?: magazine)?|la Jüdische Allgemeine|Today I Found Out|Den of Geek|World Athletics|The Guardian|le Guinness|American Heritage|le Smithsonian|Olympedia|NPR|Yahoo|Looper|Forbes|le Comité Nobel|Ms\. Magazine|le National Women’s History Museum|Billy Penn|Times Higher Education|l['’]article|le même article|la même source|ce récit|le même récit|cet article|le récit de Variety|Paris Match|Purepeople)"
A=r"(?:[Ss]elon|[Dd]['’]après|[Rr]apporte|[Ss]elon l['’]article de)"
def strip(p):
    NO=r"(?!,? (?:qui|que|cité|citée|repris|dont|à partir)\b)(?! et [A-Z])"
    q=re.split(r'(?<=[.!?…])(\s+(?:»\s+)?)',p)
    for z in range(0,len(q),2):
        t=q[z]
        if not re.search(rf"\b{A} {MED}\b",t) or len(re.findall(r"\b[Ss]elon\b|[Dd]['’]après|\brapporte\b",t))>1 or re.search(r"diverg|diffèr|contred|tandis que|au contraire|le même article",t) and '; ' in t:continue
        if ('; ' in t or ' tandis ' in t) and re.search(r"\b(parle|donne|dit|écrit|compte|cite)\b",t):continue
        u=re.sub(rf"^((?:«\s*)?)(?:Selon|D['’]après) {MED}{NO}\s*,\s*",lambda m:m[1]+'\0',t);u=re.sub(r"\0(.)",lambda m:m[1].upper(),u)
        if re.match(r"^[^,]{0,60}\b(?:1[5-9]|20)\d\d,|^(?:Avant|Au|Aux|À|En|Dans|Après|Depuis|Pour|Puis|Parmi|Entre|Pendant|Quand|Une?|Plus tôt|Plus tard|Deux|Trois|Quelques|Dès|Lors)\b[^,]*,",u):u=re.sub(rf",\s*{A} {MED}{NO},\s*",', ',u)
        else:u=re.sub(rf",\s*{A} {MED}{NO},\s*",' ',u)
        u=re.sub(rf"\s*,?\s*{A} {MED}{NO}(?=\s*[.;:!?)]|$)","",u)
        q[z]=u
    p=''.join(q).replace("malgré, ","malgré ")
    return re.sub(r"\s+([.,])",r"\1",p)
