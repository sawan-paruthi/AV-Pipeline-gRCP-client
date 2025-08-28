
SERVICE_MODEL_CONFIG = {

    "License Plate Detector": {
        "port":"192.168.248.149:50051",
        #"port":"127.0.0.1:50052",
        "file_path": "testImage.jpg",
        "models": [ "lp-yolov5mu.pt",
                    "lp-yolov6m.pt"
                    # "lp-yolov8m.pt",
                    # "lp-yolov9m.pt",
                    # "lp-yolov10m.pt",
                    # "lp-yolov11m.pt",
                    # "lp-yolo12m.pt"
                    #"lp-yolov5m.pt",
                    # "lp-yolov8s.pt",
                    # "lp-yolov8m.pt",
                    # "lp-yolov9n.pt",
                    # "lp-yolov9s.pt",
                    # "lp-yolov9m.pt",
                    # "lp-yolov10n.pt",
                    # "lp-yolov10m.pt",
                    # "lp-yolov11s.pt",
                    # "lp-yolov11n.pt",
                    # "lp-yolov12n.pt",
                    # "lp-yolov12m.pt"
                    ] #, "yolov5m.pt", "yolov5s.pt"]
    }

    #     "Object Tracking": {
    #     # "port":"192.168.248.149:50051",
    #     "port":"127.0.0.1:50054",
    #     "file_path": "input.mp4",
    #     "models": ["yolov8m.pt~trackpy"] #, "yolov5m.pt", "yolov5s.pt"]
    # }

    #     "Audio Detector": {
    #     "port":"192.168.248.149:50057",
    #     #"port":"127.0.0.1:50052",
    #     "file_path": "bike.wav",
    #     "models": [ "at-Cnn6_mAP=0.343.pth",
    #                 "at-Cnn10_mAP=0.380.pth",
    #                 "at-Cnn14_8k_mAP=0.416.pth",
    #                 "at-Cnn14_16k_mAP=0.438.pth",
    #                 "sed-Cnn14_DecisionLevelAtt_mAP=0.425.pth",
    #                 "sed-Cnn14_DecisionLevelMax_mAP=0.385.pth",
    #                 "at-Cnn14_emb32_mAP=0.364.pth",
    #                 "at-Cnn14_emb128_mAP=0.412.pth",
    #                 "at-Cnn14_emb512_mAP=0.420.pth",
    #                 "at-Cnn14_mAP=0.431.pth",
    #                 "at-DaiNet19_mAP=0.295.pth",
    #                 "at-LeeNet11_mAP=0.266.pth",
    #                 "at-LeeNet24_mAP=0.336.pth",
    #                 "at-MobileNetV1_mAP=0.389.pth",
    #                 "at-MobileNetV2_mAP=0.383.pth",
    #                 "at-Res1dNet31_mAP=0.365.pth"
    #             ] 
    # }, 

    # "Depth Estimation": {
    #     "port":"192.168.248.149:50058",
    #     # "port":"127.0.0.1:50053",
    #     "file_path": "testImage.jpg",
    #     "models": [     #"midas-dpt_beit_large_512.pt",
    #                     # "midas-dpt_beit_large_384.pt",
    #                     # "midas-dpt_beit_base_384.pt",
    #                     # "midas-dpt_levit_224.pt",
    #                     # "midas-dpt_large_384.pt",
    #                     # "midas-dpt_hybrid_384.pt",
    #                     # "midas-dpt_swin2_large_384.pt",
    #                     # "midas-dpt_swin2_tiny_256.pt",
    #                     # "midas-dpt_swin2_base_384.pt",
    #                     ## "midas-dpt_next_vit_large_384.pt"
    #                     # "midas-dpt_swin_large_384.pt",
    #                     #"midas-midas_v21_384.pt"
    #                     # "midas-midas_v21_small_256.pt"
    #                     # "midas-openvino_midas_v21_small_256.xml"
    #                 ] 
    # }

}