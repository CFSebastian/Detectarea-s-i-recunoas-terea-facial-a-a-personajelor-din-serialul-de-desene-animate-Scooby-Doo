import os

class Parameters:
    def __init__(self):
        self.base_dir = './'
        self.dir_solutie_task1 = os.path.join(self.base_dir, '463_Colt_Sebastian/task1')
        self.dir_pos_examples = os.path.join(self.base_dir, 'antrenare')
        self.dir_test_examples = os.path.join(self.base_dir,'validare/validare')  # 'exempleTest/CursVA'   'exempleTest/CMU+MIT'
        self.path_annotations = os.path.join(self.base_dir, 'validare/task1_gt_validare.txt')
        self.dir_save_files = os.path.join(self.base_dir, 'salveazaFisiere')
        if not os.path.exists(self.dir_save_files):
            os.makedirs(self.dir_save_files)
            print('directory created: {} '.format(self.dir_save_files))
        else:
            print('directory {} exists '.format(self.dir_save_files))
            
        if not os.path.exists(self.dir_solutie_task1):
            os.makedirs(self.dir_solutie_task1)
            print('directory created: {} '.format(self.dir_solutie_task1))
        else:
            print('directory {} exists '.format(self.dir_solutie_task1))

        # set the parameters
        self.dim_window = 64  # exemplele pozitive (fete de oameni cropate) au 36x36 pixeli
        self.dim_hog_cell = 8  # dimensiunea celulei
        self.dim_descriptor_cell = 64  # dimensiunea descriptorului unei celule
        self.overlap = 0.3
        self.number_positive_examples = 6713  # 6547 # numarul exemplelor pozitive
        self.number_negative_examples = 10000 # 8000 sau 7000 - nr real 6560 # numarul exemplelor negative
        self.overlap = 0.3
        self.has_annotations = False
        self.threshold = 0
