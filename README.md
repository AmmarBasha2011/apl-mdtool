# مكتبة mdtool للغة APL

مكتبة mdtool للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mdtool`.

## التثبيت

```
عمار مكتبة تحميل mdtool
```

أو من داخل مشروعك:

```apl
استورد mdtool
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mdtool`، فلازم تكون متسطبة:

```
pip install mdtool
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 37، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مدتول_وتيل_ارج_نوع_سيل_نوع` | `mdtool.util.arg_type.CellType` | دالة |
| `مدتول_وتيل_ارج_نوع_سيل_نوع_كونفيرت` | `mdtool.util.arg_type.CellType.convert` | دالة |
| `مدتول_وتيل_ارج_نوع_فرام_مدى_نوع` | `mdtool.util.arg_type.FrameRangeType` | دالة |
| `مدتول_وتيل_ارج_نوع_فرام_مدى_نوع_كونفيرت` | `mdtool.util.arg_type.FrameRangeType.convert` | دالة |
| `مدتول_وتيل_ستروكتور_بارسينج_اتوم_اسم_بارس` | `mdtool.util.structure_parsing.atom_name_parse` | دالة |
| `مدتول_وتيل_ستروكتور_بارسينج_اتوم_ماس_بارس` | `mdtool.util.structure_parsing.atom_mass_parse` | دالة |
| `مدتول_وتيل_ستروكتور_بارسينج_جراوبس_إلى_كسيز` | `mdtool.util.structure_parsing.groups_to_xyz` | دالة |
| `مدتول_وتيل_ستروكتور_بارسينج_جمّع_إلى_كسيز` | `mdtool.util.structure_parsing.group_to_xyz` | دالة |
| `مدتول_وتيل_ستروكتور_بارسينج_كسيز_إلى_تشونكس` | `mdtool.util.structure_parsing.xyz_to_chunks` | دالة |
| `مدتول_وتيل_ستروكتور_بارسينج_كسيز_إلى_جراوبس` | `mdtool.util.structure_parsing.xyz_to_groups` | دالة |
| `مدتول_وتيل_ستروكتور_بارسينج_كسيز_إلى_سبيسيفيد_اري` | `mdtool.util.structure_parsing.xyz_to_specified_array` | دالة |
| `مدتول_وتيل_ستروكتور_بارسينج_كسيز_إلى_سبيسيفيد_قائمة` | `mdtool.util.structure_parsing.xyz_to_specified_list` | دالة |
| `مدتول_وتيل_ستروكتور_بارسينج_كسيز_إلى_نبي` | `mdtool.util.structure_parsing.xyz_to_npy` | دالة |
| `مدتول_وتيل_ستروكتور_بارسينج_كورد_إلى_كسيز` | `mdtool.util.structure_parsing.coord_to_xyz` | دالة |
| `مدتول_وتيل_ستروكتور_بارسينج_مقطع_إلى_جراوبس` | `mdtool.util.structure_parsing.chunk_to_groups` | دالة |
| `مدتول_وتيل_فيج_وبيراتيون_سافيفيج` | `mdtool.util.fig_operation.savefig` | دالة |
| `مدتول_وتيل_فيج_وبيراتيون_سكاليد_فيجسيز` | `mdtool.util.fig_operation.scaled_figsize` | دالة |
| `مدتول_وتيل_كب_2_ك_ينبوت_بارسينج_بارس_سيل` | `mdtool.util.cp2k_input_parsing.parse_cell` | دالة |
| `مدتول_وتيل_نومبي_جيو_بلان` | `mdtool.util.numpy_geo.plane` | دالة |
| `مدتول_وتيل_نومبي_جيو_بوينت` | `mdtool.util.numpy_geo.point` | دالة |
| `مدتول_وتيل_نومبي_جيو_بوينت_بلان_ديستانك` | `mdtool.util.numpy_geo.point_plane_distance` | دالة |
| `مدتول_وتيل_نومبي_جيو_بوينت_بوينت_ديستانك` | `mdtool.util.numpy_geo.point_point_distance` | دالة |
| `مدتول_وتيل_نومبي_جيو_جد_سورفاك` | `mdtool.util.numpy_geo.find_surface` | دالة |
| `مدتول_وتيل_نومبي_جيو_سيل_إلى_وراب_كويفيسينتس` | `mdtool.util.numpy_geo.cell_to_wrap_coefficients` | دالة |
| `مدتول_وتيل_نومبي_جيو_فيكتور_بيتوين_تو_فيكتور` | `mdtool.util.numpy_geo.vector_between_two_vector` | دالة |
| `مدتول_وتيل_نومبي_جيو_فيكتور_فيكتور_انجل` | `mdtool.util.numpy_geo.vector_vector_angle` | دالة |
| `مدتول_وتيل_نومبي_جيو_ونوراب` | `mdtool.util.numpy_geo.unwrap` | دالة |
| `مدتول_وتيل_وس_وبيراتيون_احذف_تيمب_دير` | `mdtool.util.os_operation.remove_temp_dir` | دالة |
| `مدتول_وتيل_وس_وبيراتيون_افتراضي_ملف_اسم` | `mdtool.util.os_operation.default_file_name` | دالة |
| `مدتول_وتيل_وس_وبيراتيون_رتّب_كلمة_اند_رقم` | `mdtool.util.os_operation.sort_word_and_number` | دالة |
| `مدتول_وتيل_وس_وبيراتيون_ماك_تيمب_دير` | `mdtool.util.os_operation.make_temp_dir` | دالة |
| `مدتول_وتيل_ينكابسولاتيد_اس_اتومس_اقرأ_ويث_سيل` | `mdtool.util.encapsulated_ase.atoms_read_with_cell` | دالة |
| `مدتول_وتيل_ينكابسولاتيد_اس_اف_بوتينتيال` | `mdtool.util.encapsulated_ase.ave_potential` | دالة |
| `مدتول_وتيل_ينكابسولاتيد_اس_جريد` | `mdtool.util.encapsulated_ase.jread` | دالة |
| `مدتول_وتيل_ينكابسولاتيد_اس_ردف` | `mdtool.util.encapsulated_ase.rdf` | دالة |
| `مدتول_وتيل_ينكابسولاتيد_اس_وراب_إلى_سيل` | `mdtool.util.encapsulated_ase.wrap_to_cell` | دالة |
| `مدتول_وتيل_ينكابسولاتيد_مدا_حدّث_واتير` | `mdtool.util.encapsulated_mda.update_water` | دالة |
