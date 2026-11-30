import serial
import time
import sys

addr = 0
sector = 0
start_time = time.time()

# get serial interface, read size, and chip size

if(sys.argv == None or len(sys.argv) < 4):
    print("Error: input a serial interface, sector size (Max: 4096 bytes), and chip size (Max: 0xFFFFFF")
    quit()
    
interface = ""
rsize = 0
csize = 0
try:
    interface = sys.argv[1]
    rsize = int(sys.argv[2])
    if(rsize > 4096):
        rsize = 4096
    csize = int(sys.argv[3],16)
    if(csize > 0xFFFFFF):
        csize = 0xFFFFFF
    
except:         
    print("Example: python dump.py COM13 2048 1FFFFF")
    quit()
    
print(F"Interface: {interface}")
print(F"Sector size: {rsize} bytes")
print(F"Chip size: {csize} bytes ({hex(csize)})")

cont = input("OK? (y/n)\n")

if cont != "y": 
    quit()


# try serial interface
try:
    ser = serial.Serial (interface, 115200,timeout=3)
except:
    print("Error: Bad interface")
    quit()
    
    
# open output file
f = open("pico-spi-dump-"+str(time.time())+'.bin', 'wb')

# clear str buffer on pico
clear = "clr\r\n"
ser.write(clear.encode())
time.sleep(0.1)


# write sector size to pico
write_rsize = str('{:X}'.format(rsize))+"s\r\n"
print(write_rsize)
ser.write(write_rsize.encode())
time.sleep(0.1)



addr = 0x0
while addr < csize:
    


    if(addr%(rsize)==0):

        sector+=1
        print("reading sector ",sector,"(",hex(addr),"bytes )...")

    payload = '{:X}'.format(addr)
    payload+='h' 
    payload+='\r\n'   
    ser.write(payload.encode())
    buffer = ser.readline()[:-2].decode('utf-8')
    if not buffer:
        print("ERROR!")
        break
    
    if 'ERR' in buffer:
        print("ERROR!",addr)
        print(buffer)
        #print("Error at ",hex(payload),"! maybe I should start day trading...")
        continue  
    f.write(int(buffer,16).to_bytes(rsize,"big"))
        
    addr+=rsize

    
print("done")
ser.write(clear.encode())
ser.close()

end_time = time.time()

elapsed_time = end_time - start_time

print(f"Start Time: {start_time}")
print(f"End Time: {end_time}")
print(f"Elapsed Time: {elapsed_time:.2f} seconds")