from PIL import Image
im=Image.frombytes('RGBA',(3300,2430),open('/tmp/opencode/study.raw','rb').read())
im=im.resize((1540,1134),Image.Resampling.LANCZOS)
im.save('/tmp/opencode/study.webp',quality=84,method=6)
im=Image.open('/tmp/opencode/study.webp')
proof=Image.new('RGB',im.size,'#212121')
proof.paste(im,mask=im.getchannel('A'))
for w,h in [(1100,810),(570,420)]:
    proof.resize((w,h),Image.Resampling.LANCZOS).save('/tmp/opencode/study-%d.png'%w)
