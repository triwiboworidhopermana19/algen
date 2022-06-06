const isFile = input => 'File' in window && input instanceof File;

export {
    isFile,
}