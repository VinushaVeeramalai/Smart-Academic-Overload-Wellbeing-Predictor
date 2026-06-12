import os
+from data.synthetic_generator import generate_and_save
+from src.ml.burnout_model import train_and_save
+
+def main():
+    here = os.path.dirname(__file__)
+    csv = os.path.join(here, 'data', 'training_data.csv')
+    if not os.path.exists(csv):
+        print('Generating synthetic data...')
+        generate_and_save(n=2000, out_path=csv)
+    print('Training models...')
+    train_and_save(csv, models_dir=os.path.join(here, 'models'))
+
+if __name__ == '__main__':
+    main()
+
*** End Patch