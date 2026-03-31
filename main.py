import emoji
from prompts import prom
from chain import chain_output


print(emoji.emojize("Halo nama saya Eli :waving_hand: "))

while True:
    masukkan_topik = input("Kamu mau bertanya tentang apa?: ")
    prompt = prom()
    hasil = chain_output(prompt, masukkan_topik)
    print(hasil.content)
    if "Selesai." in hasil.content:
        print(emoji.emojize("Terima kasih sampai bertemu kembali :grinning_face_with_smiling_eyes:"))
        break