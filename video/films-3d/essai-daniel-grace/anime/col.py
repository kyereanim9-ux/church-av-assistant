from PIL import Image;import glob,sys
F=sorted(glob.glob(sys.argv[1]+'/*.jpg'));n=int(sys.argv[3]) if len(sys.argv)>3 else 5;k=-(-len(F)//n);im=Image.new('RGB',(400*n,711*k))
for i,f in enumerate(F): im.paste(Image.open(f).resize((400,711)),(400*(i%n),711*(i//n)))
im.save(sys.argv[2])
