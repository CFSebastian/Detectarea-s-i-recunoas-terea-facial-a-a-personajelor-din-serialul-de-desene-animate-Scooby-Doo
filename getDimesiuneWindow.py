from collections import Counter

annotation_files = [
    "daphne_annotations.txt",
    "fred_annotations.txt",
    "shaggy_annotations.txt",
    "velma_annotations.txt"
]

windows = []          # lista tuturor ferestrelor
size_counter = Counter()

for file in annotation_files:
    with open(file, "r") as f:
        for line in f:
            parts = line.strip().split()

            image_name = parts[0]
            xmin, ymin, xmax, ymax = map(int, parts[1:5])
            character = parts[5]

            width = xmax - xmin
            height = ymax - ymin
            area = width * height

            windows.append({
                "image": image_name,
                "xmin": xmin,
                "ymin": ymin,
                "xmax": xmax,
                "ymax": ymax,
                "character": character,
                "width": width,
                "height": height,
                "area": area
            })

            size_counter[(width, height)] += 1


# cea mai mare fereastra
largest_window = max(windows, key=lambda w: w["area"])

# cea mai mica fereastra
smallest_window = min(windows, key=lambda w: w["area"])


# cea mai comuna fereastra (dupa dimensiune)
most_common_size, frequency = size_counter.most_common(1)[0]

# fereastra mediana (dupa arie)
windows_sorted = sorted(windows, key=lambda w: w["area"])
median_index = len(windows_sorted) // 2

if len(windows_sorted) % 2 == 0:
    median_window = windows_sorted[median_index - 1]
else:
    median_window = windows_sorted[median_index]


# PRINTURI
print("Cea mai mare fereastra:")
print(f"  Latime x Inaltime: {largest_window['width']} x {largest_window['height']}  -- image: {largest_window['image']} --{largest_window['xmin']}--{largest_window['ymin']}--{largest_window['area']}")

print("\nCea mai mica fereastra:")
print(f"  Latime x Inaltime: {smallest_window['width']} x {smallest_window['height']}  -- image: {smallest_window['image']} -- {smallest_window['xmin']}-- {smallest_window['ymin']}")

print("\nCea mai comuna fereastra:")
print(f"  Latime x Inaltime: {most_common_size[0]} x {most_common_size[1]}")

print("\nFereastra mediana:")
print(f"  Latime x Inaltime: {median_window['width']} x {median_window['height']}")

print(len(windows))
####################################################################################################################
# import matplotlib.pyplot as plt
# from collections import Counter

# annotation_files = [
#     "daphne_annotations.txt",
#     "fred_annotations.txt",
#     "shaggy_annotations.txt",
#     "velma_annotations.txt"
# ]

# windows = []          # lista tuturor ferestrelor
# size_counter = Counter()
# area_counter = Counter()

# for file in annotation_files:
#     with open(file, "r") as f:
#         for line in f:
#             parts = line.strip().split()

#             image_name = parts[0]
#             xmin, ymin, xmax, ymax = map(int, parts[1:5])
#             character = parts[5]

#             width = xmax - xmin
#             height = ymax - ymin
#             area = width * height

#             windows.append({
#                 "image": image_name,
#                 "xmin": xmin,
#                 "ymin": ymin,
#                 "xmax": xmax,
#                 "ymax": ymax,
#                 "character": character,
#                 "width": width,
#                 "height": height,
#                 "area": area
#             })

#             # pentru fereastra cea mai comuna
#             size_counter[(width, height)] += 1
#             # pentru cea mai comuna arie
#             area_counter[area] += 1


# # cea mai mare fereastra
# largest_window = max(windows, key=lambda w: w["area"])

# # cea mai mica fereastra
# smallest_window = min(windows, key=lambda w: w["area"])

# # cea mai comuna fereastra (dimensiune LxH)
# most_common_size, frequency_size = size_counter.most_common(1)[0]

# # cea mai comuna arie
# most_common_area, frequency_area = area_counter.most_common(1)[0]

# # fereastra mediana (dupa arie)
# windows_sorted = sorted(windows, key=lambda w: w["area"])
# median_index = len(windows_sorted) // 2
# median_window = windows_sorted[median_index] if len(windows_sorted) % 2 == 1 else windows_sorted[median_index - 1]

# # PRINTURI
# print("Cea mai mare fereastra:")
# print(f"  Latime x Inaltime: {largest_window['width']} x {largest_window['height']}")

# print("\nCea mai mica fereastra:")
# print(f"  Latime x Inaltime: {smallest_window['width']} x {smallest_window['height']}")

# print("\nCea mai comuna fereastra (dimensiune):")
# print(f"  Latime x Inaltime: {most_common_size[0]} x {most_common_size[1]}")
# print(f"  Apare de {frequency_size} ori")

# print("\nCea mai comuna arie:")
# print(f"  Arie: {most_common_area}")
# print(f"  Apare de {frequency_area} ori")

# print("\nFereastra mediana:")
# print(f"  Latime x Inaltime: {median_window['width']} x {median_window['height']}")


# # GRAFIC: numar aparitii per arie
# areas = sorted(area_counter.keys())
# counts = [area_counter[a] for a in areas]

# plt.figure(figsize=(12,5))
# plt.bar(areas, counts)
# plt.xlabel("Aria ferestrei (L x H)")
# plt.ylabel("Numar aparitii")
# plt.title("Numar aparitii pentru fiecare dimensiune (organizare dupa arie)")
# plt.show()
#####################################################################################################
# from collections import Counter

# annotation_files = [
#     "daphne_annotations.txt",
#     "fred_annotations.txt",
#     "shaggy_annotations.txt",
#     "velma_annotations.txt"
# ]

# aspect_ratios = []
# aspect_ratio_counter = Counter()
# weighted_sum = 0
# total_area = 0

# for file in annotation_files:
#     with open(file, "r") as f:
#         for line in f:
#             parts = line.strip().split()
#             xmin, ymin, xmax, ymax = map(int, parts[1:5])

#             width = xmax - xmin
#             height = ymax - ymin

#             if height == 0:
#                 continue

#             aspect_ratio = width / height
#             area = width * height

#             aspect_ratios.append(aspect_ratio)
#             aspect_ratio_counter[round(aspect_ratio, 2)] += 1

#             weighted_sum += aspect_ratio * area
#             total_area += area


# # 1. Aspect ratio mediu
# mean_aspect_ratio = sum(aspect_ratios) / len(aspect_ratios)

# # 2. Aspect ratio median
# aspect_ratios_sorted = sorted(aspect_ratios)
# n = len(aspect_ratios_sorted)
# median_aspect_ratio = (
#     aspect_ratios_sorted[n // 2]
#     if n % 2 == 1
#     else (aspect_ratios_sorted[n // 2 - 1] + aspect_ratios_sorted[n // 2]) / 2
# )

# # 3. Aspect ratio cel mai comun (rotunjit la 2 zecimale)
# most_common_aspect_ratio, freq = aspect_ratio_counter.most_common(1)[0]

# # 4. Aspect ratio ponderat dupa arie
# weighted_aspect_ratio = weighted_sum / total_area


# # PRINTURI
# print("Aspect ratio general al ferestrelor:\n")

# print(f"Aspect ratio mediu: {mean_aspect_ratio:.3f}")
# print(f"Aspect ratio median: {median_aspect_ratio:.3f}")
# print(f"Aspect ratio cel mai comun: {most_common_aspect_ratio} (apare de {freq} ori)")
# print(f"Aspect ratio ponderat dupa arie: {weighted_aspect_ratio:.3f}")

########################################################################################################################3

# annotation_files = [
#     "daphne_annotations.txt",
#     "fred_annotations.txt",
#     "shaggy_annotations.txt",
#     "velma_annotations.txt"
# ]

# equal_wh = 0
# width_greater = 0
# height_greater = 0

# for file in annotation_files:
#     with open(file, "r") as f:
#         for line in f:
#             parts = line.strip().split()
#             xmin, ymin, xmax, ymax = map(int, parts[1:5])

#             width = xmax - xmin
#             height = ymax - ymin

#             if width == height:
#                 equal_wh += 1
#             elif width > height:
#                 width_greater += 1
#             else:
#                 height_greater += 1


# # PRINTURI
# print("Statistica ferestrelor (L vs H):\n")

# print(f"Latime = Inaltime : {equal_wh}")
# print(f"Latime > Inaltime : {width_greater}")
# print(f"Latime < Inaltime : {height_greater}")

# print(f"\nTotal ferestre: {equal_wh + width_greater + height_greater}")

###########################################################################################################################
# from collections import defaultdict

# annotation_files = [
#     #"daphne_annotations.txt",
#     #"fred_annotations.txt",
#     #"shaggy_annotations.txt",
#     "velma_annotations.txt"
# ]

# # dictionar: imagine -> numar ferestre
# windows_per_image = defaultdict(int)

# for file in annotation_files:
#     with open(file, "r") as f:
#         for line in f:
#             parts = line.strip().split()
#             image_name = parts[0]

#             windows_per_image[image_name] += 1


# # numar total ferestre si imagini
# total_windows = sum(windows_per_image.values())
# total_images = len(windows_per_image)

# # media
# average_windows_per_image = total_windows / total_images if total_images > 0 else 0


# # PRINT
# print("Statistica ferestre per imagine:\n")
# print(f"Numar total ferestre : {total_windows}")
# print(f"Numar total imagini  : {total_images}")
# print(f"Numar mediu ferestre per imagine: {average_windows_per_image:.2f}")
