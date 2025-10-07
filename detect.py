import argparse
import os
from typing import List

from ultralytics import YOLO
import cv2


def run_inference(
	source_path: str,
	weights_path: str,
	confidence_threshold: float,
	image_size: int,
	device: str,
	results_dir: str,
) -> List[str]:
	"""Run YOLOv8 inference on an image or directory and save visualized results.

	Returns a list of saved result image paths.
	"""
	model = YOLO(weights_path)
	os.makedirs(results_dir, exist_ok=True)

	# Run prediction
	results = model.predict(
		source_path,
		imgsz=image_size,
		conf=confidence_threshold,
		device=device,
		save=False,
	)

	saved_paths: List[str] = []
	for r in results:
		# r.path is original image path
		filename = os.path.basename(str(getattr(r, "path", "result.jpg")))
		out_path = os.path.join(results_dir, f"result_{filename}")
		vis_image = r.plot()
		cv2.imwrite(out_path, vis_image)
		saved_paths.append(out_path)

		# Print Safe/Unsafe verdict
		if hasattr(r, "boxes") and len(r.boxes) > 0:
			print("⚠️ Microplastics detected! Water is NOT suitable for drinking.")
		else:
			print("✅ Water is safe for drinking")

	return saved_paths


def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(description="YOLOv8 Microplastics detection (CLI)")
	parser.add_argument(
		"--source",
		required=True,
		help="Path to an image, video, or directory of images/videos",
	)
	parser.add_argument(
		"--weights",
		default="model/train22/weights/best.pt",
		help="Path to YOLOv8 weights (.pt)",
	)
	parser.add_argument(
		"--conf",
		type=float,
		default=0.25,
		help="Confidence threshold (0-1)",
	)
	parser.add_argument(
		"--imgsz",
		type=int,
		default=640,
		help="Image size for inference",
	)
	parser.add_argument(
		"--device",
		default="cpu",
		help="Device for inference, e.g., 'cpu' or '0' for first GPU",
	)
	parser.add_argument(
		"--outdir",
		default="static/results",
		help="Directory to save result images",
	)
	return parser.parse_args()


def main() -> None:
	args = parse_args()
	saved = run_inference(
		source_path=args.source,
		weights_path=args.weights,
		confidence_threshold=args.conf,
		image_size=args.imgsz,
		device=args.device,
		results_dir=args.outdir,
	)
	print("Saved results:")
	for p in saved:
		print(p)


if __name__ == "__main__":
	main()


