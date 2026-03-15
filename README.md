# 🎨 Skin Tone Detector

A modern web application that detects and analyzes skin tones from uploaded photos. Built with HTML5, CSS3, and JavaScript, this application uses advanced computer vision techniques to identify skin regions and provide detailed color analysis.

## ✨ Features

- **Photo Upload Interface**: Simple drag & drop or click to browse for image uploads
- **Advanced Skin Detection**: Uses YCrCb color space analysis for accurate skin tone identification
- **Multiple Analysis Metrics**:
  - Dominant skin tone color
  - Average skin tone color
  - Skin coverage percentage
  - Detection confidence level
- **Beautiful Modern UI**: Responsive design with gradient backgrounds and smooth animations
- **Multiple Image Formats**: Supports JPG, PNG, GIF, and WebP files
- **File Information Display**: Shows file details including name, size, and dimensions
- **Cross-platform**: Works on any modern browser without camera requirements

## 🚀 How to Use

1. **Open the Application**: Double-click `index.html` or open it in your web browser
2. **Upload a Photo**: 
   - Drag & drop an image onto the upload area, or
   - Click "📁 Choose File" to browse and select an image
3. **View Image Preview**: The uploaded image will be displayed with file information
4. **Analyze Skin Tone**: Click "🔍 Analyze Skin Tone" to begin the analysis
5. **View Results**: See detailed skin tone analysis including color codes and metrics
6. **Reset**: Click "🔄 Reset" to upload a new image

## 🔬 Technical Details

### Skin Detection Algorithm

The application uses a sophisticated multi-stage approach:

1. **YCrCb Color Space Conversion**: Converts RGB values to YCrCb for better skin detection
2. **Color Range Validation**: Checks if pixels fall within established skin tone ranges
3. **RGB Constraints**: Applies additional RGB-based filters for accuracy
4. **Ratio Analysis**: Validates color component ratios typical of human skin
5. **Variance Calculation**: Measures color consistency for confidence scoring

### Color Spaces Used

- **RGB**: Standard color representation
- **YCrCb**: Luminance-chrominance space optimized for skin detection
- **Hex**: Color codes for easy identification

### Supported Image Formats

- **JPG/JPEG**: Most common image format
- **PNG**: Lossless format with transparency support
- **GIF**: Animated and static images
- **WebP**: Modern web-optimized format

## 📱 Browser Compatibility

- ✅ Chrome 60+
- ✅ Firefox 55+
- ✅ Safari 11+
- ✅ Edge 79+
- ❌ Internet Explorer (not supported)

## 🔒 Privacy & Security

- **Local Processing**: All image analysis happens locally in your browser
- **No Data Upload**: No images or data are sent to external servers
- **No Camera Access**: No camera permissions required
- **Secure**: Uses standard web APIs with no external dependencies

## 🛠️ Requirements

- Modern web browser
- No camera or special hardware required
- Works offline once the page is loaded

## 📁 File Structure

```
skin-tone-detector/
├── index.html          # Main application file
└── README.md          # This documentation
```

## 🎯 Use Cases

- **Beauty & Cosmetics**: Find matching foundation or makeup shades from photos
- **Fashion**: Coordinate clothing colors with skin tone from reference images
- **Photography**: Analyze skin tones in existing photos for editing
- **Research**: Study skin tone variations from image collections
- **Education**: Learn about color theory and human skin diversity
- **Portfolio Analysis**: Analyze multiple photos for consistent skin tone representation

## 🔧 Customization

The application is built with modular JavaScript classes, making it easy to:

- Adjust skin detection sensitivity
- Modify color analysis algorithms
- Change UI themes and styling
- Add additional analysis features
- Integrate with other applications
- Add batch processing for multiple images

## 🐛 Troubleshooting

### No Image Upload
- Ensure you're selecting a valid image file (JPG, PNG, GIF, WebP)
- Check if the file isn't corrupted or too large
- Try refreshing the page and uploading again

### No Skin Detected
- Ensure the image contains visible skin areas
- Check if the image has good lighting and contrast
- Try uploading a different image with clearer skin visibility
- Ensure the image isn't too small or low resolution

### Poor Detection Accuracy
- Use images with clear, well-lit skin areas
- Avoid images with heavy filters or extreme color adjustments
- Ensure skin areas aren't heavily shadowed or overexposed
- Try images with natural lighting conditions

## 📈 Performance Tips

- Use images with reasonable file sizes (under 10MB for best performance)
- Ensure images have good resolution for accurate analysis
- Close other browser tabs to free up memory
- Use images with clear skin areas for better detection

## 🤝 Contributing

Feel free to improve this application by:

- Enhancing the skin detection algorithm
- Adding new analysis features
- Improving the user interface
- Optimizing performance
- Adding support for different color spaces
- Implementing batch processing capabilities

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with modern web technologies
- Inspired by computer vision research in skin detection
- Designed for accessibility and ease of use
- No camera permissions required for privacy-conscious users

---

**Note**: This application is for educational and personal use. For medical or professional applications, please consult appropriate experts and consider additional validation methods.
