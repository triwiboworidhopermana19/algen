const isTop = (position) => {
    const currentPosition = position === undefined ? window.scrollY ?? 0 : position

    return currentPosition <= 60
}

const isMiddle = (position) => {
    const currentPosition = position === undefined ? window.scrollY ?? 0 : position

    return currentPosition > 60

}

const getTop = (evt) => {
    if (evt) return window.pageYOffset || evt.target.scrollTop || 0

    return window.pageYOffset ?? 0
}

export {
    isTop,
    isMiddle,
    getTop,
}