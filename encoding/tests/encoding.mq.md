---
import:
  enc: "std:encoding"
---

# @exec encoding_test

## main

**二进制 = [0, 255, 128]**

**b64二进制 = enc.base64编码字节(二进制)**

**b64解回 = enc.base64解码字节(b64二进制.value)**

**b64非UTF8文本 = enc.base64解码文本("AP+A")**

**b64文本 = enc.base64编码文本("hello")**

**b64文本回 = enc.base64解码文本(b64文本.value)**

**b64坏长度 = enc.base64解码字节("abc")**

**b64坏填充 = enc.base64解码字节("A=AA")**

**b64非零填充 = enc.base64解码字节("AB==")**

**hex二进制 = enc.hex编码字节(二进制)**

**hex解回 = enc.hex解码字节("00FF80")**

**hex文本 = enc.hex编码文本("hi")**

**hex文本回 = enc.hex解码文本(hex文本.value)**

**hex奇数 = enc.hex解码字节("abc")**

**hex坏字 = enc.hex解码字节("zz")**

**b32文本 = enc.base32编码文本("hello")**

**b32文本回 = enc.base32解码文本(b32文本.value)**

**b32二进制 = enc.base32编码字节(二进制)**

**b32解回 = enc.base32解码字节(b32二进制.value)**

**b32坏填充1 = enc.base32解码字节("MZXW6==A")**

**b32坏填充2 = enc.base32解码字节("MZXW6Y==")**

`return {b64二进制: b64二进制.value, b64解回: b64解回.value, b64非UTF8码: b64非UTF8文本.code, b64文本: b64文本.value, b64文本回: b64文本回.value, b64坏长度码: b64坏长度.code, b64坏填充码: b64坏填充.code, b64非零填充码: b64非零填充.code, hex二进制: hex二进制.value, hex解回: hex解回.value, hex文本: hex文本.value, hex文本回: hex文本回.value, hex奇数码: hex奇数.code, hex坏字码: hex坏字.code, b32文本: b32文本.value, b32文本回: b32文本回.value, b32解回: b32解回.value, b32坏填充码: [b32坏填充1.code, b32坏填充2.code]}`
