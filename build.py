import base64, pathlib, shutil
root=pathlib.Path('/home/hatch/workspace/portfolio')
html=(root/'template.html').read_text()
a=root/'site/assets'
def uri(p,mime): return f"data:{mime};base64,"+base64.b64encode(pathlib.Path(p).read_bytes()).decode()
emb=html
for k,f in [('%%PORTRAIT%%','portrait.webp'),('%%ROBOT%%','portrait-robot.webp'),('%%EYEL%%','eye-left.webp'),('%%EYER%%','eye-right.webp'),('%%CHROMEA%%','chrome-a.webp')]:
    emb=emb.replace(k,uri(a/f,'image/webp'))
emb=emb.replace('%%OWL%%',uri('/home/hatch/workspace/ofinder-brand/ask-owl-happy.svg','image/svg+xml'))
(root/'site/index-embedded.html').write_text(emb)
ext=html.replace('%%PORTRAIT%%','assets/portrait.webp').replace('%%ROBOT%%','assets/portrait-robot.webp')\
 .replace('%%EYEL%%','assets/eye-left.webp').replace('%%EYER%%','assets/eye-right.webp')\
 .replace('%%CHROMEA%%','assets/chrome-a.webp').replace('%%OWL%%','assets/ofi-owl.svg')
(root/'site/index.html').write_text(ext)
shutil.copy('/home/hatch/workspace/ofinder-brand/ask-owl-happy.svg',a/'ofi-owl.svg')
print('index',len(ext)//1024,'KB embedded',len(emb)//1024,'KB')
